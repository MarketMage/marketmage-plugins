#!/usr/bin/env python3
"""Writes each skill's references/costs.md from the actors' live Store pricing, and copies the
shared references from scripts/shared/ into the plugin's one shared/ folder, which every skill reads
as `shared/<name>.md` (`../../shared/` from its folder). A file no longer in scripts/shared/ is removed
from shared/, and a stray copy of a shared file in a skill's own references/ is removed. Which
judgement parts a skill reads is set by its SKILL.md's pointers (skills.json's `"judgement"` is checked
by check.py). Run after any price change:

    python3 scripts/sync-references.py

It reads the public actor details from api.apify.com (no sign-in). An actor that isn't public yet
has no public details: its pricing comes from `scripts/pending-pricing.json`, a snapshot read from
the private actor with the Apify CLI (`--refresh-pending`, signed in as the actor's owner), and its
table says the prices are pending publication. Once the actor is public, the live price replaces
the snapshot, and CI's check fails until costs.md is regenerated.

Prices come from the pricing entry in force now (the latest `pricingInfos` entry whose `startedAt`
is in the past). A future-dated entry is shown as "from <date>": its new events are listed with that
date and its price changes noted, so a scheduled change is never quoted early.

With --check it writes nothing and exits 1 when a costs.md is out of date (run in CI). A file
written before a scheduled price started still passes after the start date (it already shows it
"from <date>"); a pricing entry added since the file was written fails it. Set
SYNC_REFERENCES_NOW to an ISO date to check as of another day.
"""
from __future__ import annotations

import datetime
import json
import os
import pathlib
import shutil
import subprocess
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
# The shipped plugin folder, from the marketplace's plugins[0].source (the one source of truth);
# everything else in the repo stays out of it.
sys.path.insert(0, str(ROOT / 'scripts'))
from plugin_dir import plugin_dir  # noqa: E402

PLUGIN = plugin_dir(ROOT)
SKILLS = json.loads((ROOT / 'scripts' / 'skills.json').read_text())
SHARED = ROOT / 'scripts' / 'shared'
PENDING = ROOT / 'scripts' / 'pending-pricing.json'
TIERS = [('FREE', 'Free'), ('BRONZE', 'Bronze'), ('SILVER', 'Silver'), ('GOLD', 'Gold+')]


def public_actor(name: str) -> dict | None:
    try:
        with urllib.request.urlopen(f'https://api.apify.com/v2/acts/cleanpull~{name}', timeout=30) as r:
            return json.loads(r.read())['data']
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


def private_actor(name: str) -> dict:
    """The owner's view of a private actor, through the signed-in Apify CLI (never reads the token)."""
    r = subprocess.run(['npx', '-y', 'apify-cli@1.10.0', 'api', 'GET', f'/v2/acts/cleanpull~{name}'],
                       capture_output=True, text=True, timeout=300)
    d = json.loads(r.stdout)
    d = d.get('data', d)
    return {
        'title': d['title'],
        'defaultRunOptions': {'memoryMbytes': d['defaultRunOptions'].get('memoryMbytes')},
        'pricingInfos': d['pricingInfos'],
    }


def actor(name: str, pending: dict, refresh: bool) -> dict:
    a = public_actor(name)
    if a is not None:
        pending.pop(name, None)
        return a
    if refresh or name not in pending:
        if '--check' in sys.argv:
            raise SystemExit(f'{name}: not public and not in {PENDING.name}; run with --refresh-pending')
        pending[name] = private_actor(name)
    return {**pending[name], 'pending': True}


def money(v: float) -> str:
    per_k = v * 1000
    return f'${per_k:,.2f}' if per_k >= 0.1 else f'${per_k:,.3f}'


def started(p: dict) -> datetime.datetime:
    v = p.get('startedAt') or p.get('createdAt') or '1970-01-01T00:00:00Z'
    return datetime.datetime.fromisoformat(v.replace('Z', '+00:00'))


def utcnow() -> datetime.datetime:
    # SYNC_REFERENCES_NOW (ISO date) stands in for the clock, for testing the --check rule.
    v = os.environ.get('SYNC_REFERENCES_NOW')
    if v:
        return datetime.datetime.fromisoformat(v.replace('Z', '+00:00')).astimezone(datetime.timezone.utc)
    return datetime.datetime.now(datetime.timezone.utc)


def created(p: dict) -> datetime.datetime:
    v = p.get('createdAt') or p.get('startedAt') or '1970-01-01T00:00:00Z'
    return datetime.datetime.fromisoformat(v.replace('Z', '+00:00'))


def pricing_now(a: dict, as_of: datetime.datetime) -> tuple[dict, dict | None]:
    """The pricing in force at `as_of` (the latest entry whose startedAt has passed), and the next
    future-dated entry if one is scheduled. A scheduled change is never quoted before its date."""
    infos = sorted(a['pricingInfos'], key=started)
    past = [p for p in infos if started(p) <= as_of] or infos[:1]
    future = [p for p in infos if started(p) > as_of]
    return past[-1], (future[0] if future else None)


def check_times(actors: list[dict], now: datetime.datetime) -> list[datetime.datetime]:
    """The moments a costs.md could have been generated at and still be right: now, or any time
    since the newest pricing entry was created. A file written before a scheduled entry started
    stays valid after it starts (it already quoted it "from <date>"), so CI doesn't turn red on
    the day by itself; a pricing entry added after the file was written always fails the check."""
    newest = max((created(p) for a in actors for p in a['pricingInfos']), default=now)
    times = {now, min(newest, now)}
    for a in actors:
        for p in a['pricingInfos']:
            if newest <= started(p) <= now:
                times.add(started(p) - datetime.timedelta(seconds=1))
                times.add(started(p))
    return sorted(t for t in times if newest <= t <= now or t == now)


def tier_prices(e: dict) -> list[float]:
    tiered = e.get('eventTieredPricingUsd') or {}
    return [tiered.get(t, {}).get('tieredEventPriceUsd', e.get('eventPriceUsd', 0)) for t, _ in TIERS]


# Actors MarketMage runs with `residentialRetry: false` (shared/known-limits.md, "Sites that don't answer
# the standard read"): their residential events never fire in a MarketMage run, so the table says so in
# plain words instead of the Store's own title.
NO_RESIDENTIAL_RETRY = {
    'listing-quality-checker', 'any-store-product-monitor', 'shopify-store-scraper', 'promotions-monitor',
    'tech-stack-detector', 'reviews-monitor', 'supplier-price-finder', 'made-in-china-scraper',
    'barcode-price-checker', 'google-trends-scraper',
}


def event_title(name: str, key: str, title: str) -> str:
    if name in NO_RESIDENTIAL_RETRY and key.startswith('residential'):
        return 'Read through residential addresses (never in a MarketMage run: `residentialRetry` is off)'
    return title


def table(name: str, a: dict, as_of: datetime.datetime) -> str:
    current, future = pricing_now(a, as_of)
    events = current['pricingPerEvent']['actorChargeEvents']
    lines = [f'### `cleanpull/{name}`: {a["title"]}', '']
    if a.get('pending'):
        lines += [
            '**Pending:** this actor is not public yet. Its prices below are the ones set on it, and apply once it is published. '
            'Until then, runs of it fail with "Actor not found": say the job is coming soon and offer the skill\'s other steps.',
            '',
        ]
    lines += [
        f'Default memory {a["defaultRunOptions"].get("memoryMbytes")} MB. Prices per 1,000 events, by Apify plan:',
        '',
        '| Event | What it is | ' + ' | '.join(t for _, t in TIERS) + ' |',
        '| --- | --- | ' + ' | '.join('---' for _ in TIERS) + ' |',
    ]
    for key, e in events.items():
        main = ' (main)' if e.get('isPrimaryEvent') else ''
        lines.append(f'| `{key}`{main} | {event_title(name, key, e["eventTitle"])} | ' + ' | '.join(money(p) for p in tier_prices(e)) + ' |')
    if future:
        date = started(future).date().isoformat()
        new = future['pricingPerEvent']['actorChargeEvents']
        for key, e in new.items():
            if key not in events:
                lines.append(f'| `{key}` | {event_title(name, key, e["eventTitle"])} (from {date}; not charged before) | '
                             + ' | '.join(money(p) for p in tier_prices(e)) + ' |')
        changed = [k for k in new if k in events and tier_prices(new[k]) != tier_prices(events[k])]
        gone = [k for k in events if k not in new]
        notes = []
        for k in changed:
            was, now = tier_prices(events[k]), tier_prices(new[k])
            moved = [f'{money(n)} on {t}' for (_, t), w, n in zip(TIERS, was, now) if w != n]
            kept = [t for (_, t), w, n in zip(TIERS, was, now) if w == n]
            notes.append(f'`{k}` becomes ' + ', '.join(moved) + (f' ({", ".join(kept)} unchanged)' if kept else ''))
        notes += [f'`{k}` is no longer charged' for k in gone]
        added = any(k not in events for k in new)
        lines += ['', f'**From {date}:** ' + ('; '.join(notes) + '. ' if notes else '')
                  + (f'The events marked "from {date}" start then. ' if added else '')
                  + ('Other prices stay the same. ' if not notes else '')
                  + f'Before {date}, quote the current prices: the per-run estimates in the skills use them and run slightly low from that date (the spending limit covers the difference).']
    return '\n'.join(lines)


def main() -> None:
    check = '--check' in sys.argv
    stale: list[str] = []
    cache: dict[str, dict] = {}
    pending = json.loads(PENDING.read_text()) if PENDING.exists() else {}
    before = json.dumps(pending, sort_keys=True)
    refresh = '--refresh-pending' in sys.argv
    # One price file for all skills (shared/prices.md): the rules and each actor's table once, instead of a
    # copy in every skill's costs.md (20 copies were 128 KB of the plugin; 0.4.33). A skill's costs.md keeps
    # only its own estimates and names its actors.
    every = sorted({n for spec in SKILLS.values() for n in spec['runs'] + spec['pricesOnly']})
    for name in every:
        cache[name] = actor(name, pending, refresh)
    now = utcnow()
    prices_head = [
            '# Prices',
            '',
            'Every actor\'s Store pricing, in one file for all skills (each skill\'s own estimates are in its `costs.md`) (regenerate with `scripts/sync-references.py`; CI fails when it is out of date).',
            'Estimate with the Bronze column: the paid-plan price (Silver and Gold pay less), so no paid-plan user pays more than you said.',
            'Where the Free column differs, free-plan users pay that price: at the approval, quote its figure too, in the same line ("This costs about USD 0.09 (about USD 0.17 on Apify\'s free plan), at most USD 0.32"), so they never pay more than you said either. These prices are for that one approval line before a yes (`running.md`, "Before any run"), never for cost lines elsewhere.',
            'Every run also has a start event of $0.00005 per GB of memory.',
            '',
            '## Estimate and spending limit',
            '',
            'The approval line gives the estimate and the most it can cost: "This costs about USD 0.35, at most USD 0.53." The "at most" figure is the spending limit below, always said (`running.md`, "Before any run", items 4 to 6).',
            '- **The estimate:** the counted worst case of what is planned (its high end), each event at its Bronze price × the count the input can return (change events included where the read repeats one this account made). Item 5\'s USD 0.25 bound for a go-ahead in the message compares the estimate, never the spending limit.',
            '- **The spending limit (said as "at most"):** max(1.5 × the estimate, the estimate + USD 0.15), from the estimate as said at the approval (the free-plan figure when higher), rounded up to the cent (said USD 0.17: limit USD 0.32); never above a budget or allowance the user gave. One run\'s `maxTotalChargeUsd` is the limit; several runs on one yes: each floored run gets its floor first (below), and the rest is split across the others in proportion to their high ends; when the floors together come to more than the limit, the limit is raised to their sum. It sits above the estimate so a job finishes instead of stopping part-way (owner\'s rule of 9 Nov 2026: a supplier read capped near its estimate stopped after 1 of 7 ideas). It is said at every approval: users are told the most a run can cost them.',
            '- **Floors** (per-search reserves the actor holds before it starts; a cap under one stops a read part-way): `supplier-price-finder`, its high end + USD 0.02 per idea per Alibaba source (AliExpress is read with `aliexpress-scraper`, which reserves nothing ahead, so its cap is the formula\'s share with no floor); `marketplace-search-scanner`, its high end + USD 0.02 per keyword per service marketplace (eBay, Etsy, Walmart, Target, Best Buy, Home Depot, Lowe\'s).',
            '- **No yes needed** (estimate USD 0.05 or less): no line is said; the cap follows the same formula from the run\'s own high end.',
            '- **Watches** keep their monthly estimate and their own Max cost per run (`watchlists.md`); this limit is for one-off checks.',
        '',
        '## Prices',
        '',
    ]

    def render_prices(as_of: datetime.datetime) -> str:
        return '\n'.join(prices_head + [x for name in every for x in (table(name, cache[name], as_of), '')])

    prices = SHARED / 'prices.md'
    if check:
        have = prices.read_text() if prices.exists() else None
        if have is None or all(have != render_prices(t) for t in check_times([cache[n] for n in every], now)):
            stale.append('scripts/shared/prices.md')
    else:
        prices.write_text(render_prices(now))
    # The shared references ship once, in the plugin's shared/ folder: 20 copies (one per skill) made
    # the plugin about 7 MB in 473 files (0.4.28); one copy keeps it small.
    shipped = PLUGIN / 'shared'
    shipped.mkdir(exist_ok=True)
    names = {f.name for f in SHARED.glob('*.md')}
    for f in sorted(SHARED.glob('*.md')):
        if check:
            if not (shipped / f.name).exists() or (shipped / f.name).read_text() != f.read_text():
                stale.append(f'{PLUGIN.name}/shared/{f.name}')
        else:
            shutil.copy(f, shipped / f.name)
    for f in sorted(shipped.iterdir()):
        if f.name not in names:
            if check:
                stale.append(f'{PLUGIN.name}/shared/{f.name} (not in scripts/shared/)')
            else:
                f.unlink()
    for skill, spec in SKILLS.items():
        actors = spec['runs'] + spec['pricesOnly']
        refs = PLUGIN / 'skills' / skill / 'references'
        refs.mkdir(parents=True, exist_ok=True)
        for name in sorted(names):
            if (refs / name).exists():
                if check:
                    stale.append(f'{PLUGIN.name}/skills/{skill}/references/{name} (a copy of shared/{name})')
                else:
                    (refs / name).unlink()
        own = '\n'.join([
            '# Costs',
            '',
            'The rules (the estimate, the spending limit, floors) and every actor\'s prices: `shared/prices.md`. '
            'This skill\'s actors: ' + ', '.join(f'`cleanpull/{n}`' for n in actors) + '.',
            '',
            '## This skill\'s estimates',
            '',
        ] + spec.get('caps', [])) + '\n'
        if check:
            have = (refs / 'costs.md').read_text() if (refs / 'costs.md').exists() else None
            if have != own:
                stale.append(f'{PLUGIN.name}/skills/{skill}/references/costs.md')
        else:
            (refs / 'costs.md').write_text(own)
            print(skill, ', '.join(actors))
    # /marketmage (claude.ai) and /marketmage:marketmage (Claude Code) are the marketmage skill itself (a
    # skill answers to /<skill> on claude.ai and /<plugin>:<skill> in Claude Code). There is no command of
    # that name: a command would shadow the skill, and claude.ai refuses a command description over 500
    # characters, too short for the welcome skill's triggers.
    if check and json.dumps(pending, sort_keys=True) != before:
        stale.append(PENDING.name)
    elif not check:
        PENDING.write_text(json.dumps(pending, indent=1) + '\n')
        # The multi-turn evals' recorded first turns carry copies of these files: bring them up to date too.
        subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name('eval_history.py')), 'refresh'], check=True)
    if check:
        if stale:
            print('Out of date (run scripts/sync-references.py):', ', '.join(stale))
            sys.exit(1)
        print('references up to date')


if __name__ == '__main__':
    main()
