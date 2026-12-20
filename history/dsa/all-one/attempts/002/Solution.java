import java.util.HashMap;

class AllOne {
    private final HashMap<String,Integer> map;
    private int maxCount = Integer.MIN_VALUE, minCount = Integer.MAX_VALUE;
    private String maxCountKey = "", minCountKey = "";

    public AllOne() { map = new HashMap<>(); }

    public void inc(String key) {
        int count = map.getOrDefault(key, 0) + 1;
        map.put(key, count);
        if (minCountKey.isEmpty()) {
            minCountKey = key;
            minCount = count;
        }
        if (count > maxCount) {
            maxCount = count;
            maxCountKey = key;
        }
    }

    public void dec(String key) {
        int count = map.get(key) - 1;
        if (maxCountKey.isEmpty()) {
            maxCountKey = key;
            maxCount = count;
        }
        if (count == 0) map.remove(key);
        else map.put(key, count);
        if (count == 0) {
            minCount = Integer.MAX_VALUE;
            minCountKey = "";
            for (var entry : map.entrySet()) {
                if (entry.getValue() < minCount) {
                    minCount = entry.getValue();
                    minCountKey = entry.getKey();
                }
            }
        } else if (count < minCount) {
            minCount = count;
            minCountKey = key;
        }
    }

    public String getMaxKey() { return maxCountKey; }
    public String getMinKey() { return minCountKey; }
}
