## Learner submission
Type: DSA

Question:

Design a data structure to store the strings' count with the ability to return the strings with minimum and maximum counts.



Implement the `AllOne` class:

- `AllOne()` Initializes the object of the data structure.
- `inc(String key)` Increments the count of the string `key` by `1`. If `key` does not exist in the data structure, insert it with count `1`.
- `dec(String key)` Decrements the count of the string `key` by `1`. If the count of `key` is `0` after the decrement, remove it from the data structure. It is guaranteed that `key` exists in the data structure before the decrement.
- `getMaxKey()` Returns one of the keys with the maximal count. If no element exists, return an empty string `""`.
- `getMinKey()` Returns one of the keys with the minimum count. If no element exists, return an empty string `""`.

Pattern&#x20;

HashMap

Approach:

- Class variable map, maxCount=Integer.MIN, maxCountKey=Empty, minCount=Integer.MAX, minCountKey=empty
- Initalize - map = new HashMap()
- Inc(key) - Get current key count default to 0 incrmeent by 1. Update map for that key. If currentKeyCount > mAxCount. Update maxcount and maxCountKey
- Dec(key) - Get current key count decrement by 1.  if count = 0 remove the key, else update map. If count==0 find new minKey and minCount else currentKeyCount < minCount update minCount and minCountKey
- getMaxKey - return MaxKey value&#x20;
- getMinKey - return MinKey value

TC: avg. o(1) as we using the map data structure. Decrement in worst case can be o(n) as we need to loop all the elements to find new min values&#x20;

SC: o(n) storing all the element in map 

## Coach capture
2026-12-14T12:56:42.012250-08:00 · Initial attempt. Empty minimum search resets to original sentinels. Counts assumed to fit int.
