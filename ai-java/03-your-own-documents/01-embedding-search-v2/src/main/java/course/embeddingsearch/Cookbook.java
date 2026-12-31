package course.embeddingsearch;

import static dev.langchain4j.store.embedding.filter.MetadataFilterBuilder.metadataKey;

import course.embeddingsearch.Recipes.Recipe;
import dev.langchain4j.data.document.Metadata;
import dev.langchain4j.data.segment.TextSegment;
import dev.langchain4j.model.embedding.EmbeddingModel;
import dev.langchain4j.store.embedding.EmbeddingSearchRequest;
import dev.langchain4j.store.embedding.filter.Filter;
import dev.langchain4j.store.embedding.inmemory.InMemoryEmbeddingStore;
import java.nio.file.Path;
import java.util.List;
import java.util.Map;

/** The cookbook with LangChain4j: a store keeps the texts, their places on the map, and facts about them. */
public class Cookbook {

    /** The name of a recipe, and how well it fits. */
    public record Hit(String name, double score) {
    }

    private final EmbeddingModel model;
    private final InMemoryEmbeddingStore<TextSegment> store;

    private Cookbook(EmbeddingModel model, InMemoryEmbeddingStore<TextSegment> store) {
        this.model = model;
        this.store = store;
    }

    /** Puts all recipes on the map. */
    public static Cookbook of(EmbeddingModel model, List<Recipe> recipes) {
        var store = new InMemoryEmbeddingStore<TextSegment>();
        var texts = recipes.stream().map(r -> TextSegment.from(r.name() + ". " + r.text(), Metadata.from(Map.of("name", r.name(), "minutes", r.minutes(), "meat", r.meat() ? "yes" : "no")))).toList();
        store.addAll(model.embedAll(texts).content(), texts);
        return new Cookbook(model, store);
    }

    /** The best recipes that fit well enough. */
    public List<Hit> find(String wish, int count, double enough) {
        return find(wish, count, enough, null);
    }

    /** The best recipes among those that meet a condition. */
    public List<Hit> find(String wish, int count, double enough, Filter condition) {
        var request = EmbeddingSearchRequest.builder().queryEmbedding(model.embed(wish).content())
                .filter(condition).maxResults(count).minScore(enough).build();
        return store.search(request).matches().stream().map(m -> new Hit(m.embedded().metadata().getString("name"), m.score())).toList();
    }

    static Filter readyIn(int minutes) {
        return metadataKey("minutes").isLessThanOrEqualTo(minutes);
    }

    static Filter withoutMeat() {
        return metadataKey("meat").isEqualTo("no");
    }

    public void save(Path file) {
        store.serializeToFile(file);
    }

    /** Reads a saved cookbook. No recipe has to be put on the map again. */
    public static Cookbook load(EmbeddingModel model, Path file) {
        return new Cookbook(model, InMemoryEmbeddingStore.fromFile(file));
    }
}
