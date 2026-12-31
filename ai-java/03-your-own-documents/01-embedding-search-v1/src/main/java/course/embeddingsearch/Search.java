package course.embeddingsearch;

import course.embeddingsearch.Recipes.Recipe;
import java.io.IOException;
import java.util.Comparator;
import java.util.List;
import java.util.Locale;
import java.util.stream.IntStream;

/** Finds recipes, by their words or by their meaning. */
public class Search {

    /** A recipe, and how well it fits. */
    public record Hit(Recipe recipe, double similarity) {
    }

    private final Meaning meaning;
    private final List<Recipe> recipes;
    private final List<float[]> places;

    /** Puts all recipes on the map once. After that, only the questions are new. */
    public Search(Meaning meaning, List<Recipe> recipes) throws IOException, InterruptedException {
        this.meaning = meaning;
        this.recipes = recipes;
        this.places = meaning.of(recipes.stream().map(r -> r.name() + ". " + r.text()).toList());
    }

    /** The recipes nearest to the question. */
    public List<Hit> byMeaning(String question, int count) throws IOException, InterruptedException {
        float[] place = meaning.of(List.of(question)).getFirst();
        return IntStream.range(0, recipes.size())
                .mapToObj(i -> new Hit(recipes.get(i), Meaning.similarity(place, places.get(i))))
                .sorted(Comparator.comparingDouble(Hit::similarity).reversed()).limit(count).toList();
    }

    /** The recipes that contain one of the longer words of the question. */
    static List<Recipe> byWords(List<Recipe> recipes, String question) {
        var words = List.of(question.toLowerCase(Locale.ROOT).split("\\W+")).stream().filter(w -> w.length() > 3).toList();
        return recipes.stream().filter(r -> words.stream().anyMatch((r.name() + " " + r.text()).toLowerCase(Locale.ROOT)::contains)).toList();
    }
}
