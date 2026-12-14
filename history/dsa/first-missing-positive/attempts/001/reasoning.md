# Learner submission — 2026-12-13T19:41:11.738809-08:00

Practice DSA

Question

Given an unsorted integer array `nums`. Return the *smallest positive integer* that is *not present* in `nums`.

Approach

- Create a set for lookup
- Loop through nums and if item is greater than 0 and less than equal to size of the array add to set
- Start another loop with 1 and which ever first non-seen value in loopkup means is missing. Return i+1
- Else nums.size+1

TC: o(n)

SC: o(n)

## Coach clarification — 2026-12-13T19:41:11.738809-08:00

What are the first and last values of i, the lookup expression, and the return expression on a miss? What accounts for the time and space claims?

## Learner clarification — 2026-12-13T19:43:19-08:00

1. Start i from 1 till i <= nums.length. If set does not contain i return i, else after loop return nums.length+1. 2. TC O(n) as we loop twice and set lookup is O(1) on average. SC O(n) as set can store n elements.
