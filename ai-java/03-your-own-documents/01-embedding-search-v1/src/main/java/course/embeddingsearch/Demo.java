package course.embeddingsearch;

import course.embeddingsearch.Recipes.Recipe;
import course.tape.Tape;
import java.util.List;
import java.util.stream.Collectors;

/** A cookbook that understands what somebody feels like eating. */
public class Demo {

    static final List<String> WISHES = List.of("something spicy from India", "a dessert for a birthday", "seafood", "it is so hot today");

    public static void main(String[] args) throws Exception {
        try (var tape = Tape.open(); var meaning = new Meaning(tape.url())) {
            System.out.println("Searching for words");
            for (String wish : WISHES) {
                var found = Search.byWords(Recipes.ALL, wish);
                print("%-40s %s", wish, found.isEmpty() ? "nothing" : found.stream().map(Recipe::name).collect(Collectors.joining(", ")));
            }

            System.out.println("\nA place on the map");
            float[] soup = meaning.of(List.of("soup")).getFirst();
            print("soup is a list of %d numbers: %.3f, %.3f, %.3f ...", soup.length, soup[0], soup[1], soup[2]);
            for (String other : List.of("stew", "salad", "bicycle")) {
                print("soup and %-8s %.2f", other, Meaning.similarity(soup, meaning.of(List.of(other)).getFirst()));
            }

            System.out.println("\nSearching for meaning");
            var search = new Search(meaning, Recipes.ALL);
            for (String wish : WISHES) {
                print("%-40s %s", wish, search.byMeaning(wish, 2).stream().map(h -> "%s %.2f".formatted(h.recipe().name(), h.similarity())).collect(Collectors.joining(", ")));
            }

            System.out.println("\nWhat the map does not understand");
            for (String wish : List.of("something for a freezing winter evening", "dinner without meat", "repair a bicycle")) {
                var hit = search.byMeaning(wish, 1).getFirst();
                print("%-40s %s %.2f", wish, hit.recipe().name(), hit.similarity());
            }
        }
    }

    private static void print(String text, Object... values) {
        System.out.println("  " + text.formatted(values));
    }
}
