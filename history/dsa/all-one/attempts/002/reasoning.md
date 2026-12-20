## Learner submission
inc(key) - if mincountkey == empty we update minCountKey and minCount to currentKeyCount
dec(key) - if maxCountKey == empty we update the maxCountKey and maxCount to currentKeyCount. During dec if remove the key and it is last key in map we again make the minCount=default and minCountKey=empty
TC: I still see worst case is o(n) 

## Coach capture
2026-12-14T13:04:27.633813-08:00 · Partial revision of [001](../001/reasoning.md). Keep previous operations, pattern, scan rationale and space claim. The new TC emphasizes worst case. No new average claim. Empty means the stored key is "". Use post-update counts. The existing minimum scan already resets on last removal.
