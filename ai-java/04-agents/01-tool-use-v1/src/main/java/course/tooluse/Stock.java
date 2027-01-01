package course.tooluse;

import java.math.BigDecimal;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

/** The stock of a garden shop. Ordinary Java, without any idea of language models. */
public class Stock {

    /** How many there are, and what one costs. */
    record Item(int count, BigDecimal price) {
    }

    private final Map<String, Item> items = new TreeMap<>(String.CASE_INSENSITIVE_ORDER);

    public Stock() {
        items.put("rake", new Item(12, new BigDecimal("18.50")));
        items.put("spade", new Item(0, new BigDecimal("24.00")));
        items.put("watering can", new Item(37, new BigDecimal("9.90")));
        items.put("wheelbarrow", new Item(3, new BigDecimal("79.00")));
    }

    /** The names of all articles. */
    public List<String> articles() {
        return List.copyOf(items.keySet());
    }

    /** How many are in the shop. */
    public String count(String article) {
        Item item = items.get(article);
        return item == null ? "unknown article, known are " + items.keySet() : item.count() + " pieces";
    }

    /** What several pieces cost. Java calculates, and not the model. */
    public String price(String article, int pieces) {
        Item item = items.get(article);
        if (item == null) {
            return "unknown article, known are " + items.keySet();
        }
        return pieces < 1 ? "the number of pieces must be at least 1" : item.price().multiply(BigDecimal.valueOf(pieces)) + " euros";
    }
}
