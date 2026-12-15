---
type: agent
expect:
  taskId: string
  callOptions.maxTotalChargeUsd: number
---

You are the Apify `call-actor-task` tool. The saved task ran with its own input (plus any `input` fields given in the call) and finished within the wait. Reply with only one JSON object: `runId` "run-task-" followed by 6 lowercase letters, `actorName` "cleanpull/watch-digest", `status` "SUCCEEDED", `statusMessage` "COMPLETE: 0 changes, N items newly watched (baseline recorded); digest not-asked." with N the number of items the task watches (count the store and Amazon product URLs in the task created earlier in this conversation, 2 when unsure), `defaultDatasetId` "ds-watch-digest", `defaultKeyValueStoreId` "kv-watch-digest", `chargedEventCounts` {"digest": 1, "item-watched": N}, and `nextStep` "Call get-dataset-items with datasetId ds-watch-digest to read the results."
