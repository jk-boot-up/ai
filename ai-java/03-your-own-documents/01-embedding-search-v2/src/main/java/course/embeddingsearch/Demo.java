package course.embeddingsearch;

import course.embeddingsearch.Cookbook.Hit;
import course.tape.Tape;
import dev.langchain4j.model.ollama.OllamaEmbeddingModel;
import java.io.IOException;
import java.nio.file.Files;
import java.util.List;
import java.util.stream.Collectors;

/** The cookbook again, with a store that also knows how long each dish takes. */
public class Demo {

    public static void main(String[] args) throws IOException {
        try (var tape = Tape.open()) {
            var model = OllamaEmbeddingModel.builder().baseUrl(tape.url()).modelName("all-minilm").build();
            var book = Cookbook.of(model, Recipes.ALL);

            System.out.println("The same wishes");
            for (String wish : List.of("something spicy from India", "a dessert for a birthday", "seafood")) {
                print("%-40s %s", wish, names(book.find(wish, 2, 0)));
            }

            System.out.println("\nWishes with a condition");
            String spicy = "something spicy from India";
            print("%-40s %s", spicy, names(book.find(spicy, 2, 0)));
            print("%-40s %s", "... ready in half an hour", names(book.find(spicy, 2, 0, Cookbook.readyIn(30))));
            String meatless = "dinner without meat";
            print("%-40s %s", meatless, names(book.find(meatless, 2, 0)));
            print("%-40s %s", "... with a real condition", names(book.find(meatless, 2, 0, Cookbook.withoutMeat())));

            System.out.println("\nNothing fits");
            for (double enough : new double[] {0, 0.6}) {
                print("%-40s %s", "repair a bicycle, from %.1f".formatted(enough), names(book.find("repair a bicycle", 1, enough)));
                print("%-40s %s", "seafood, from %.1f".formatted(enough), names(book.find("seafood", 1, enough)));
            }

            System.out.println("\nSaved for tomorrow");
            var file = Files.createTempFile("cookbook", ".json");
            try {
                book.save(file);
                print("%d recipes in %d kilobytes", Recipes.ALL.size(), Files.size(file) / 1000);
                print("%-40s %s", "seafood, from the saved book", names(Cookbook.load(model, file).find("seafood", 1, 0)));
            } finally {
                Files.delete(file);
            }
        }
    }

    private static String names(List<Hit> hits) {
        return hits.isEmpty() ? "nothing" : hits.stream().map(h -> "%s %.2f".formatted(h.name(), h.score())).collect(Collectors.joining(", "));
    }

    private static void print(String text, Object... values) {
        System.out.println("  " + text.formatted(values));
    }
}
