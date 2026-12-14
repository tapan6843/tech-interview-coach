class Service {
    private final Reservation reservation = new Reservation();

    boolean confirm() { return reservation.confirm(); }
    boolean cancel() { return reservation.cancel(); }
    String state() { return reservation.state(); }
}
