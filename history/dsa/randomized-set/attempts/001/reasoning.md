# Learner submission — 2026-12-13T16:07:36.796287-08:00

Practice DSA

Question

Implement the `RandomizedSet` class:

- `RandomizedSet()` Initializes the `RandomizedSet` object.
- `bool insert(int val)` Inserts an item `val` into the set if not present. Returns `true` if the item was not present, `false` otherwise.
- `bool remove(int val)` Removes an item `val` from the set if present. Returns `true` if the item was present, `false` otherwise.
- `int getRandom()` Returns a random element from the current set of elements (it's guaranteed that at least one element exists when this method is called). Each element must have the **same probability** of being returned.

Approach

- Store every value in hash map and key is val&#x20;
- Insert if val present we return false, else we put the value
- Remove if present remove, else return false
- When getRandom() is called we use java random function based on the size of the map. Random number generated within the size of the value and will provide the map key

TC&#x20;

o(1)

SC

o(n) : n is number of element in map

## Coach clarification — 2026-12-13T16:07:36.796287-08:00

How does the generated number select a key? What justifies the time claim for each method?

## Learner clarification — 2026-12-13T16:11:23-08:00

I was assuming we can access the map key using the random number as index in O(1). Insert and remove are O(1) on average because of hashing.
