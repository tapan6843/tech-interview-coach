class TestRunner {
    public static void main(String[] args) {
        RandomizedSet s = new RandomizedSet();
        for (String op : args) {
            switch (op.charAt(0)) {
                case 'i' -> System.out.println(s.insert(Integer.parseInt(op.substring(1))));
                case 'r' -> System.out.println(s.remove(Integer.parseInt(op.substring(1))));
                case '?' -> System.out.println(s.getRandom());
                default -> throw new IllegalArgumentException();
            }
        }
    }
}
