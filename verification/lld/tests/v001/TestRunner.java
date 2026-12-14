class TestRunner {
    public static void main(String[] actions) {
        Service service = new Service();
        for (String action : actions) {
            boolean accepted = switch (action) {
                case "confirm" -> service.confirm();
                case "cancel" -> service.cancel();
                default -> throw new IllegalArgumentException(action);
            };
            System.out.println(action + " " + accepted + " " + service.state());
        }
    }
}
