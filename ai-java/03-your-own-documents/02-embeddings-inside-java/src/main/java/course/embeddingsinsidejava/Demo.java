package course.embeddingsinsidejava;

import dev.langchain4j.model.embedding.EmbeddingModel;
import dev.langchain4j.model.embedding.onnx.allminilml6v2.AllMiniLmL6V2EmbeddingModel;
import dev.langchain4j.store.embedding.CosineSimilarity;
import java.util.List;
import java.util.stream.Collectors;
import java.util.stream.IntStream;

/** The cookbook works on a boat without internet: the model is inside the Java program. */
public class Demo {

    public static void main(String[] args) {
        EmbeddingModel model = new AllMiniLmL6V2EmbeddingModel();                  // no address, no key, no other program

        System.out.println("A model inside a jar");
        float[] soup = model.embed("soup").content().vector();
        print("soup is a list of %d numbers: %.3f, %.3f, %.3f ...", soup.length, soup[0], soup[1], soup[2]);

        System.out.println("\nThe same search");
        var book = new Cookbook(model, Recipes.ALL);
        for (String wish : List.of("something spicy from India", "a dessert for a birthday", "seafood", "it is so hot today")) {
            print("%-32s %s", wish, book.find(wish, 2).stream().map(h -> "%s %.2f".formatted(h.recipe().name(), h.similarity())).collect(Collectors.joining(", ")));
        }

        System.out.println("\nAnother language");
        for (String wish : List.of("seafood", "pescado y marisco", "Fisch und Meeresfrüchte")) {
            print("%-32s %s", wish, book.find(wish, 1).stream().map(h -> "%s %.2f".formatted(h.recipe().name(), h.similarity())).collect(Collectors.joining(", ")));
        }

        System.out.println("\nMany guests at once");
        var wishes = IntStream.range(0, 40).mapToObj(i -> "a dish for guest " + i).toList();
        var alone = wishes.stream().map(w -> model.embed(w).content()).toList();
        var together = wishes.parallelStream().map(w -> model.embed(w).content()).toList();
        boolean same = IntStream.range(0, wishes.size()).allMatch(i -> CosineSimilarity.between(alone.get(i), together.get(i)) > 0.9999);
        print("%d wishes, one after another and all at once: %s", wishes.size(), same ? "the same places" : "different places");
    }

    private static void print(String text, Object... values) {
        System.out.println("  " + text.formatted(values));
    }
}
