class Solution {
    static int maxIndex(int[] values) {
        int best = 0;
        int index = 0;
        for (int i = 0; i < values.length; i++) {
            if (values[i] > best) {
                best = values[i];
                index = i;
            }
        }
        return index;
    }
}
