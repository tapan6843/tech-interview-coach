import java.io.*;
class TestRunner {
    public static void main(String[] args) throws IOException {
        var reader = new BufferedReader(new InputStreamReader(System.in));
        String line;
        while ((line = reader.readLine()) != null) {
            var obj = new AllOne();
            for (String op : line.split(" ")) {
                switch (op.charAt(0)) {
                    case '+' -> obj.inc(op.substring(1));
                    case '-' -> obj.dec(op.substring(1));
                    default -> System.out.print("[" + (op.equals("min") ? obj.getMinKey() : obj.getMaxKey()) + "]");
                }
            }
            System.out.println();
        }
    }
}
