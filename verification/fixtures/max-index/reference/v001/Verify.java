import java.util.Arrays;

class Verify {
    public static void main(String[] args) {
        int checked = 0;
        for (int n = 1; n <= 4; n++) {
            int count = (int) Math.pow(3, n);
            for (int encoding = 0; encoding < count; encoding++) {
                int[] a = new int[n];
                int digits = encoding;
                for (int i = 0; i < n; i++) {
                    a[i] = digits % 3 - 1;
                    digits /= 3;
                }
                int[] sorted = a.clone();
                Arrays.sort(sorted);
                int index = Solution.maxIndex(a);
                if (index < 0 || index >= n || a[index] != sorted[n - 1]) {
                    throw new AssertionError(Arrays.toString(a));
                }
                checked++;
            }
        }
        System.out.println(checked);
    }
}
