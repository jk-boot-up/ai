package course.nextword;

import java.util.ArrayList;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Random;

/** Many short sentences from an invented cookbook. They are put together by chance, so that the project needs no download. */
final class Recipes {

    private Recipes() {
    }

    /** Sentences that all differ from each other. Fewer than 300 are possible. */
    static List<String> sentences(int count, long seed) {
        if (count > 250) {
            throw new IllegalArgumentException("the cookbook does not have so many different sentences: " + count);
        }
        var random = new Random(seed);
        var all = new LinkedHashSet<String>();
        while (all.size() < count) {
            all.add(sentence(random));
        }
        return new ArrayList<>(all);
    }

    private static String sentence(Random r) {
        String[][] cooked = {{"soup", "warm", "a big pot"}, {"cake", "golden", "the oven"}, {"bread", "crisp", "the oven"}, {"sauce", "thick", "a small pan"}, {"rice", "soft", "a small pot"},
            {"stew", "warm", "a big pot"}, {"pie", "golden", "the oven"}, {"pasta", "soft", "a big pot"}, {"porridge", "thick", "a small pot"}, {"omelette", "golden", "a small pan"}};
        String[] dish = pick(r, cooked);
        return switch (r.nextInt(5)) {
            case 0 -> "cook the " + dish[0] + " in " + dish[2] + " until it is " + dish[1];
            case 1 -> "stir the " + dish[0] + " with " + pick(r, "a wooden spoon", "a big spoon", "a fork") + " and add " + pick(r, "salt", "pepper", "butter", "sugar", "a little water");
            case 2 -> "cut the " + pick(r, "onions", "carrots", "apples", "potatoes", "peppers", "pears") + " into " + pick(r, "small", "thin", "big") + " " + pick(r, "pieces", "slices");
            case 3 -> "take the " + dish[0] + " out of " + dish[2] + " and let it rest for " + pick(r, "two", "five", "ten", "twenty") + " minutes";
            default -> "serve the " + dish[0] + " with " + pick(r, "butter", "cheese", "fresh herbs", "a little salt", "warm bread") + " while it is " + dish[1];
        };
    }

    @SafeVarargs
    private static <T> T pick(Random r, T... choices) {
        return choices[r.nextInt(choices.length)];
    }
}
