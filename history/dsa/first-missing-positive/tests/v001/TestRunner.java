import java.io.*;
import java.util.*;
class TestRunner {
    public static void main(String[] args) throws IOException {
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        for (String line; (line = in.readLine()) != null;) {
            StringTokenizer tokens = new StringTokenizer(line);
            int[] nums = new int[tokens.countTokens()];
            for (int i = 0; i < nums.length; i++) nums[i] = Integer.parseInt(tokens.nextToken());
            System.out.println(new Solution().firstMissingPositive(nums));
        }
    }
}
