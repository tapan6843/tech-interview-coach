class Examples {
    static boolean palindrome(String s, int left, int right) {
        while (left < right) {
            if (s.charAt(left++) != s.charAt(right--)) return false;
        }
        return true;
    }

    static String longest(String s) {
        String best = "";
        int left = 0;
        for (int right = 0; right < s.length(); right++) {
            while (!palindrome(s, left, right)) left++;
            if (right - left + 1 > best.length()) best = s.substring(left, right + 1);
        }
        return best;
    }

    static String twoSum(int[] values, int target) {
        for (int i = 0; i < values.length; i++) {
            for (int j = i + 1; j < values.length; j++) {
                if (values[i] + values[j] == target) return i + "," + j;
            }
        }
        return "none";
    }

    public static void main(String[] args) {
        if (args[0].equals("palindrome")) {
            System.out.println(longest(args[1]));
        } else {
            int[] values = new int[args.length - 2];
            for (int i = 0; i < values.length; i++) values[i] = Integer.parseInt(args[i + 2]);
            System.out.println(twoSum(values, Integer.parseInt(args[1])));
        }
    }
}
