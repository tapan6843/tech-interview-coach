class Solution {
    int firstMissingPositive(int[] nums) {
        for (int i = 0; i < nums.length; ++i) {
            while (nums[i] > 0 && nums[i] <= nums.length && nums[nums[i]-1] != nums[i]) {
                int v = nums[i];
                nums[i] = nums[v-1];
                nums[v-1] = v;
            }
        }
        for (int i = 0; i < nums.length; ++i)
            if (nums[i] != i+1) return i+1;
        return nums.length+1;
    }
}
