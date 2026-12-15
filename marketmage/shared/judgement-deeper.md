# Judgement: going deeper, a conversation that narrows

Part of the judgement rules (`judgement.md` is the core). **Read only after the user says yes to going deeper** (the offer below, or their own "go deeper", "help me shape this", "what should I sell instead?" after an answer), never for a quick answer: quick ideas table, verdict and short default stay exactly as they are. Going deeper is not a bigger report: it starts from the user's vision, offers two or three reasoned directions, presses on one thing at a time while remembering what's ruled in and out, and ends on a concrete next action. Facts layer unchanged: signal table, thresholds, verdict rule and the four For you labels.

## The offer

- **In the existing offer line,** never a line of its own: "Want the full detail, or shall we go deeper and shape this around what you'd actually sell?" (find-products). In validate, not in the first answer's scorecard (its one offer is the full detail, so nothing competes with the next move): "Shall we go deeper on the version you'd build?" comes as one of the full detail's follow-ups. Other flows name their own deeper part in the same line ("what it opens up for you", spy-store). Yes to detail -> full detail as now; yes to deeper -> starts here. The offer is that line and nothing more: no teaser beside it (no related version, rising search or figure of what going deeper would find), so the short default stays exactly as short.
- **Once per conversation.** Once made, later answers keep the plain offer line.
- **A shape the user asks for wins:** "everything" still gets everything; "just the table" gets no offer.

## 1. The user's vision, in one or two sharp questions

- **Only what isn't known yet.** Profile (budget, fulfilment, channel, experience, goal) and everything the user said in this chat are known: never ask again. Restate what they set in one line, in their words ("Got it: things you'd use on your own dog, bought again and again, with a first order in the hundreds, not thousands.").
- **About the buyer and their taste:** "Who do you picture buying it?", "What do you know or use a lot?", "Anything you'd rule out (bulky, fragile, sizes, seasonal)?". One or two, never a form. Knowing the buyer is a real edge: say why in a few words when it helps.
- **The estimate goes in the same message** (`running.md`, "Before any run"), with what the directions read will look at, in plain words, the known-limits line when it applies ("Amazon US shows review text only to signed-in shoppers, so I'll read the same products on Amazon UK."), and how long it takes. End on "Answer that and say go", so answering and saying yes is one turn. No runs in this turn.
- **Without a profile,** one of the two questions may be the one profile band that changes the directions (roughly what a first order could be: under $250, under $1k, $1k-5k, more), when the user hasn't said it; never the five profile questions here.
- **About 120 words, 150 at most,** in the shape below: their rules in one line, questions with no examples beyond a few words, then the read and its estimate in two short sentences with **the estimate and its maximum** ("it costs about USD 0.40, at most USD 0.60", plus the free-plan figure only where it differs: `running.md`, item 4), never a figure per run and never a spending limit.

```
Got it: <their rules, in their words>.
1. <question, one line; a reason in a few words at most>
2. <question, one line>                                   (only when needed)
Then I'll <the read: one sentence, at most three things it looks at>. <the known-limits line, when it applies>
It costs about USD <H>, at most USD <its spending limit>. About <N> minutes. Answer that and say go.
```

## 2. The directions: 2 or 3 reasoned hunches, never verdicts

- **Never invented.** Every candidate starts from a fact already read in this chat: a rising search, TikTok listing, chart entry, leader's 1-star share, rival's new arrival. Rank candidates by the user's own stated priorities (beginner who said "rebuy": a rebuy beats the most TikTok units), and read the top 3 deeper in one directions read (skill's step sets out its runs: one run per source for all three, never one run per direction).
- **A candidate that clashes with a rule the user set** is dropped, or kept with the clash named in its card ("comes in glass-thickness versions, close to the sizes you'd rule out"; "own-label wipes start at 3,000 packs, past the 'hundreds, not thousands' you set").
- **Each direction is a short card,** these lines and nothing more, one fact each, every number from a row read in this chat:
  - **the direction and who it's for,** in the user's words ("Paw balm that doesn't leave greasy prints, for big-dog owners in winter");
  - **Demand:** one fact (TikTok units of the top listing, the Amazon sales floor, a rising search with its rise and its period, "over 12 months");
  - **The gap:** one fact: a complaint with its count ("7 of 31 low reviews on the 3 leaders say 'greasy prints'": `judgement-complaints.md` for the bar a complaint must clear; below it, "a hint"), a price band with few strong listings, a variant the rising searches name that the leaders' titles don't carry, or a pitch no advertiser uses;
  - **The failure points they named come first in the gap** (e.g. "light gets in at the nose", "the strap tangles in my hair", "earplugs hurt after 6 hours"). User names what went wrong with what they've tried -> the complaint read for that direction searches leaders' low reviews for those failure points first, and "The gap" cites the reviews that mention them, with the count ("4 of 19 low reviews say light gets in at the nose"), or says plainly that no buyer review read mentioned them ("no low review read mentions the strap catching hair: your own experience is the evidence so far"). **Premium-price evidence is never the gap:** "Kitsch sells 4,000+ a month at double the median" shows buyers pay more, so it goes under Demand or a "Room to charge more" line, not The gap;
  - **The median is the summary's, as given** (never "double the USD 11.29 median" when the search summary said USD 9.99): a direction's median or typical price is the search summary's `priceMedian` for that direction's own search, quoted as it stands, never worked out again from a few rows or remembered from another search;
  - **High fees are said in Feasibility:** search summary's `fees.medianFeePercentOfPrice` 30% or more -> Feasibility line says so in plain words, with the price it applies at ("Amazon's fees take about 39% at USD 9.99"): it is often why a premium version matters;
  - **Feasibility:** factory price and minimum order against their band ("USD 1.20–1.90 a tin at 200 tins"), or one-unit price for dropship;
  - **The open question,** with the check that settles it ("do these factories make a non-greasy formula? Ask 2 of them for samples").
- **No verdict on a direction:** no market label, no For you label, no score. A direction is a hypothesis; `validate` is still the gate before money; the card's open question says what would settle it.
- **Lead with the one that fits them best,** in one line saying why ("Your dog fits the first two."). The rest waits for "tell me more about #2".
- **At most 400 words** for the whole answer with 3 cards (aim about 300), in this shape. **Each card at most 90 words:** a title line and four lines, each one fact with one number, about 15 words, no second figure, no "and" joining two facts. User's rules not restated (they were, at the yes); opening is one line.

```
Three directions. <which fits them best, and why, in one line>.

**1. <the direction>, for <who, in their words>**
- Demand: <one fact>.
- The gap: <one fact>.
- Feasibility: <factory price at a minimum order, against their band>.
- Open question: <it>: <the check that settles it>.
**2. …**   **3. …**   (same four lines)

Where we are: leaning <x> · <y> kept · set aside: <z> (<reason, 3 to 6 words>).
Next step: <the move, one line>.
Or: "<follow-up>" · "<follow-up>"
```

- **A card at its right size** (about 50 words):

```
**1. Paw balm that doesn't leave greasy prints**, for big-dog owners in winter
- Demand: "paw balm for cracked paws" searches +140% over 12 months.
- The gap: 7 of 31 low reviews on the 3 leaders say "greasy prints on the floor".
- Feasibility: USD 1.20–1.90 a tin at 200 tins (factory list prices).
- Open question: do these factories make a non-greasy formula? Ask 2 for samples.
```

- **"Where we are" adds nothing new:** names only, each reason a few words, no fact a card already gave. Next step one line, follow-ups one line.
- **Totals come from the numbers on the same line:** first order's cash = unit price x the minimum order that line quotes, both ends of a range worked from those two figures (USD 1.90–2.18 × 200 = USD 380–436), never rounded into a different range.
- **Rising searches in a card:** only one about the direction's own product (never a search for another animal or product that happened to come back for the term); term low-volume (`summary.lowVolume`) or rise a breakout -> say "from a small base" beside the percentage.
- **Plain sentences, no analyst notation:** no "· 3 for · 1 against", thresholds or signal names in the deeper turns; every turn opens with a plain answer to what the user asked, in text, before any card, chart or table.
- **Nothing else in this answer:** no paragraph on sources or method, no table, no list of what was left out beyond the set-aside part of "Where we are". Source that came back empty for a direction is a few words in its gap line ("complaints not read yet"), never a note. Limit already said at the yes (known-limits line, "reviews are a sample") is not said again.

## 3. A conversation that converges

- **The user's own question is answered first,** every turn.
- **Each turn ends on one Next step, plus at most two follow-ups** phrased as the user would say them (`running-results.md`, "At most two follow-ups"): today's rule, unchanged.
- **"Where we are", one line, only when something moves** (a direction ruled in, leaning, kept or set aside): "Where we are: leaning paw balm (fits your dog and a small first order) · wipes kept · set aside: poop bags (leaders at 18,400 reviews; a price game)." Not on a turn where nothing moved.
- **Pressing on one direction** (its complaints, factory price at their quantity, timing: `judgement-timing.md`, advertisers) reuses rows already read: no cost said. Press needing a new read under USD 0.05 just runs; over that, its one estimate and a yes (`running.md`, "Before any run"). Press for one direction's complaints is the complaint brief (`judgement-complaints.md`).
- **Turn sizes:** press or comparison about 150 words; converging turn (shortlist and its plan) at most 220 words, aiming at about 180: pick and its reason in two or three short lines (one fact each, no restating a card), "Where we are" in one line, the `Brief:` line, Next step in one line, follow-ups in one line. "Everything" still gets everything. Converging turn, in this shape (no more than two reason lines of about 12 words, each one fact a card hasn't already said, and one line of about 25 words for the option that comes second):

```
I'd pick <x> for you: <the reason in their terms, one line>.
- <one fact>.
- <one fact>.
<the other option, one line: what it has, and why it comes second>.
Where we are: leaning <x> · <y> kept · set aside: <z>.
To pick this up in another chat, paste: `Brief: <pick> · <channel> · <budget band> · set aside: <names>`   (notebook off, at the shortlist; 15 words at most)
Next step: <the move, one line>.
Or: "<follow-up>" · "<follow-up>"
```

## 4. The working brief: what the conversation remembers

Kept in the chat, never shown whole unless the user asks for it:

```
Vision: things I'd use on my own dog · rebuy · not a trend      (the user's words)
Constraints: $1k–5k · own Shopify store · first order in the hundreds
Kept: paw balm (leaning) · wipes
Set aside: poop bags (leaders at 18,400 reviews; price game)
Open: non-greasy formula: do factories make it?
```

- **A set-aside idea keeps its reason and never comes back** in a card, shortlist or follow-up unless the user reopens it themselves; may be named only as set aside.
- **A contradiction** ("actually, Amazon") gets one question ("Switch to Amazon for all three, or just this one?"), then brief is updated.
- **Each limit is said once per conversation** (a known limit, what a source can't see), not once per turn.

## 5. Balance

- One fact per card line and one open question per direction. A caveat that doesn't change a direction waits for "tell me more".
- The user's stated priorities rank the directions, not the biggest number.
- Lens-only signals stay in the lens: "TikTok thin" never lowers an FBA seller's Amazon direction (`judgement-for-you.md`, "The lenses, as data").

## 6. The end: a shortlist and a concrete action

- **Within about 6 turns,** reach a shortlist of one or two that fit their vision, and a concrete action: launch plan (`launch-plan`), sample requests (`suppliers` at their quantity), a `validate` check, or a watch. Money at stake -> test comes before the spend: samples, small first batch, and a stop rule agreed with numbers before any ads.
- **Across chats:** notebook off -> one line to paste next time, like the `Profile:` line, given once at the shortlist: "To pick this up in another chat, paste: `Brief: dog paw balm, non-greasy, lick-safe · own Shopify store · $1k–5k · first order in the hundreds · set aside: poop bags`". With the notebook on: `notebook-use.md`, "Going deeper". User's vision text is never stored in the notebook.

## In other flows

Same shape (offer once, only what isn't known, facts from rows, one next step, "Where we are" when something moves), with each flow's own deeper part:
- **validate: "The version you'd build"** (offer: "…or shall we go deeper on the version you'd build?"; or the user describes their version: a bundle, a feature, a price). One answer of about 200 words: their price against the band (margin at their price, after their channel's fees); **the premium rung** when their price is above `priceP75` (how many listings sit above it and how many of those carry sales badges, from rows read); leaders' complaints as the reason a buyer pays more, from the complaint brief (`judgement-complaints.md`: leaders' text not read yet -> its read offered with its one estimate, never filled in); and **the factory spec that carries the fix** (which factory offers list it, else "ask for it as a custom part"). A part of their plan that is only a hunch ("women-only branding") is called a hunch, kindly, with the read that would turn it into a reason to pay. Timing question -> the timing reading (`judgement-timing.md`).
- **suppliers and launch-plan: supplier reality per direction:** each kept direction's first-order cash (unit price x minimum order) against their band, and which offers list the fix. Complaint brief or deeper conversation led here -> spec sheet's first line and listing's title and first bullet lead with the fix, and price position adds the "if ten more sellers arrive" floor (`judgement-timing.md`).
- **market-scan:** timing reading when the question is about timing (`judgement-timing.md`).
- **spy-store and reviews-watch** carry their own deeper part in their skill (what a rival's store opens up for the user; the complaint brief on a rival, the user's own complaints turned into fixes).

## Cost, said only at the approval

Deeper step that costs money gets one estimate and a yes, in the message that asks the vision questions or proposes the read; press that reuses rows says nothing about cost; session allowance the user offered covers deeper steps silently (`running.md`, "Before any run": unchanged).
