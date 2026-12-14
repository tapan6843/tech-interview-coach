import java.util.*;
class RandomizedSet {
    private final ArrayList<Integer> items = new ArrayList<>();
    private final HashMap<Integer,Integer> positions = new HashMap<>();
    private final Random rng = new Random();
    public boolean insert(int v) {
        if (positions.containsKey(v)) return false;
        positions.put(v, items.size());
        items.add(v);
        return true;
    }
    public boolean remove(int v) {
        Integer i = positions.remove(v);
        if (i == null) return false;
        int tail = items.removeLast();
        if (i < items.size()) {
            items.set(i, tail);
            positions.put(tail, i);
        }
        return true;
    }
    public int getRandom() {
        return items.get(rng.nextInt(items.size()));
    }
}
