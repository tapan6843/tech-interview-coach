class TestRunner {
    public static void main(String[] args) {
        int[] values = new int[args.length];
        for (int i = 0; i < args.length; i++) {
            values[i] = Integer.parseInt(args[i]);
        }
        System.out.println(Solution.maxIndex(values));
    }
}
