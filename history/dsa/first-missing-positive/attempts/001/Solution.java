import java.util.HashSet;

class Solution {
    int firstMissingPositive(int[] nums) {
        HashSet<Integer> seen = new HashSet<>();
        for (int item : nums) {
            if (item > 0 && item <= nums.length) seen.add(item);
        }
        for (int i = 1; i <= nums.length; i++) {
            if (!seen.contains(i)) return i;
        }
        return nums.length + 1;
    }
}
