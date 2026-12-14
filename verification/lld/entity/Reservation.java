class Reservation {
    private enum State { HELD, CONFIRMED, CANCELLED }
    private State state = State.HELD;

    String state() { return state.name().toLowerCase(java.util.Locale.ROOT); }

    boolean confirm() {
        if (state != State.HELD) return false;
        state = State.CONFIRMED;
        return true;
    }

    boolean cancel() {
        if (state == State.CANCELLED) return false;
        state = State.CANCELLED;
        return true;
    }
}
