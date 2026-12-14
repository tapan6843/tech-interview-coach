class Service {
    private Reservation state = Reservation.HELD;

    String state() { return state.name().toLowerCase(java.util.Locale.ROOT); }

    boolean confirm() {
        if (state == Reservation.CONFIRMED) return false;
        state = Reservation.CONFIRMED;
        return true;
    }

    boolean cancel() {
        if (state == Reservation.CANCELLED) return false;
        state = Reservation.CANCELLED;
        return true;
    }
}
