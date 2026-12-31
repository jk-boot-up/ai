package course.embeddingsinsidejava;

import java.util.List;

/** A small cookbook. */
final class Recipes {

    /** A dish, how long it takes, whether there is meat or fish in it, and what it is like. */
    record Recipe(String name, int minutes, boolean meat, String text) {
    }

    static final List<Recipe> ALL = List.of(
            new Recipe("Lentil soup", 40, false, "A thick, hot soup with lentils and carrots that warms you up."),
            new Recipe("Tomato salad", 10, false, "Fresh tomatoes with basil and olive oil, served cold."),
            new Recipe("Chocolate cake", 70, false, "A sweet cake with dark chocolate and cream."),
            new Recipe("Grilled trout", 25, true, "A whole fish from the grill with lemon and herbs."),
            new Recipe("Pancakes", 20, false, "Thin and golden from the pan, with sugar or jam. Children love them."),
            new Recipe("Beef stew", 150, true, "Tender beef, cooked slowly with onions and red wine."),
            new Recipe("Iced melon", 15, false, "Frozen melon with mint, a cool refreshment."),
            new Recipe("Vegetable curry", 35, false, "Spicy vegetables in coconut milk with rice."));

    private Recipes() {
    }
}
