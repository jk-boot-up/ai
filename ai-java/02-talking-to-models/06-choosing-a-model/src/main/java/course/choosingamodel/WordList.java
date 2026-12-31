package course.choosingamodel;

import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;

/** Looks for certain words. No model at all. */
public class WordList implements Candidate {

    private static final Map<String, List<String>> WORDS = new LinkedHashMap<>();

    static {
        WORDS.put("damage", List.of("broken", "crack", "damaged", "missing part"));
        WORDS.put("bill", List.of("invoice", "money", "pay", "euros"));
        WORDS.put("delivery", List.of("parcel", "order", "arrived", "address"));
    }

    @Override
    public Choice sort(String letter) {
        String text = letter.toLowerCase(Locale.ROOT);
        for (var e : WORDS.entrySet()) {
            if (e.getValue().stream().anyMatch(text::contains)) {
                return new Choice(e.getKey(), 1);
            }
        }
        return new Choice("question", 0);
    }
}
