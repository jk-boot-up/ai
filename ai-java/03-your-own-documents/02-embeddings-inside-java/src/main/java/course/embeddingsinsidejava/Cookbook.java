package course.embeddingsinsidejava;

import course.embeddingsinsidejava.Recipes.Recipe;
import dev.langchain4j.data.embedding.Embedding;
import dev.langchain4j.data.segment.TextSegment;
import dev.langchain4j.model.embedding.EmbeddingModel;
import dev.langchain4j.store.embedding.CosineSimilarity;
import java.util.Comparator;
import java.util.List;
import java.util.stream.IntStream;

/** Finds recipes by their meaning. It does not know where the model lives, and does not have to. */
public class Cookbook {

    /** A recipe, and how well it fits. */
    public record Hit(Recipe recipe, double similarity) {
    }

    private final EmbeddingModel model;
    private final List<Recipe> recipes;
    private final List<Embedding> places;

    public Cookbook(EmbeddingModel model, List<Recipe> recipes) {
        this.model = model;
        this.recipes = recipes;
        this.places = model.embedAll(recipes.stream().map(r -> TextSegment.from(r.name() + ". " + r.text())).toList()).content();
    }

    public List<Hit> find(String wish, int count) {
        Embedding place = model.embed(wish).content();
        return IntStream.range(0, recipes.size())
                .mapToObj(i -> new Hit(recipes.get(i), CosineSimilarity.between(place, places.get(i))))
                .sorted(Comparator.comparingDouble(Hit::similarity).reversed()).limit(count).toList();
    }
}
