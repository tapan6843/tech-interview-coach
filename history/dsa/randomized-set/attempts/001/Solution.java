import java.util.HashMap;
import java.util.Random;

class RandomizedSet {
    private final HashMap<Integer,Integer> map = new HashMap<>();
    private final Random random = new Random();

    public boolean insert(int val) {
        if (map.containsKey(val)) return false;
        map.put(val, val);
        return true;
    }

    public boolean remove(int val) {
        if (!map.containsKey(val)) return false;
        map.remove(val);
        return true;
    }

    public int getRandom() {
        int index = random.nextInt(map.size());
        // Literal expression of the assumed positional key access.
        return map.keySet().get(index);
    }
}
