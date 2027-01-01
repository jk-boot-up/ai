package course.agentmemory;

import java.util.List;
import java.util.Locale;

/** What the café has, and what is in it. */
public final class Card {

    /** Something to eat or drink. */
    record Item(String name, List<String> contains) {
    }

    private static final List<Item> ITEMS = List.of(
            new Item("apple cake", List.of("apples", "flour", "eggs")), new Item("nut cake", List.of("nuts", "flour", "eggs")),
            new Item("carrot cake", List.of("carrots", "nuts", "eggs")), new Item("lemon cake", List.of("lemons", "flour", "eggs")),
            new Item("coffee", List.of()), new Item("tea", List.of()), new Item("lemonade", List.of("lemons")));

    private Card() {
    }

    /** Everything without the things that the guest must not have. Java decides this, and not the model. */
    public static List<String> safeFor(List<String> allergies) {
        return ITEMS.stream().filter(item -> allergies.stream().noneMatch(a -> touches(item, a))).map(Item::name).toList();
    }

    private static boolean touches(Item item, String allergy) {
        String a = allergy.toLowerCase(Locale.ROOT).strip();                       // "apple" and "apples" are the same
        return item.name().contains(a) || item.contains().stream().anyMatch(c -> c.contains(a) || a.contains(c));
    }
}
