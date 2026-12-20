import java.util.HashMap;
import java.util.LinkedHashSet;
import java.util.Map;

public class AllOne {
    private static final class Bucket {
        final int count;
        final LinkedHashSet<String> keys = new LinkedHashSet<>();
        Bucket prev, next;

        Bucket(int count) {
            this.count = count;
        }
    }

    private final Map<String, Bucket> where = new HashMap<>();
    private final Bucket head = new Bucket(0);
    private final Bucket tail = new Bucket(0);

    public AllOne() {
        head.next = tail;
        tail.prev = head;
    }

    public void inc(String key) {
        Bucket from = where.getOrDefault(key, head);
        int count = from.count + 1;
        Bucket to = from.next;
        if (to == tail || to.count != count) {
            to = insertAfter(from, count);
        }
        to.keys.add(key);
        where.put(key, to);
        if (from != head) removeFrom(from, key);
    }

    public void dec(String key) {
        Bucket from = where.get(key); // Guaranteed to exist
        if (from.count == 1) {
            where.remove(key);
        } else {
            int count = from.count - 1;
            Bucket to = from.prev;
            if (to == head || to.count != count) {
                to = insertAfter(from.prev, count);
            }
            to.keys.add(key);
            where.put(key, to);
        }
        removeFrom(from, key);
    }

    public String getMinKey() {
        return head.next == tail ? "" : head.next.keys.iterator().next();
    }

    public String getMaxKey() {
        return tail.prev == head ? "" : tail.prev.keys.iterator().next();
    }

    private Bucket insertAfter(Bucket left, int count) {
        Bucket bucket = new Bucket(count);
        bucket.prev = left;
        bucket.next = left.next;
        left.next.prev = bucket;
        left.next = bucket;
        return bucket;
    }

    private void removeFrom(Bucket bucket, String key) {
        bucket.keys.remove(key);
        if (bucket.keys.isEmpty()) {
            bucket.prev.next = bucket.next;
            bucket.next.prev = bucket.prev;
        }
    }
}
