package course.embeddingsearch;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import course.embeddingsearch.Recipes.Recipe;
import course.tape.Tape;
import dev.langchain4j.model.embedding.EmbeddingModel;
import dev.langchain4j.model.ollama.OllamaEmbeddingModel;
import java.nio.file.Path;
import java.util.List;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

/** The store, with the recorded places of the real model. */
class CookbookTest {

    private final Tape tape = Tape.open();
    private final EmbeddingModel model = OllamaEmbeddingModel.builder().baseUrl(tape.url()).modelName("all-minilm").build();
    private final Cookbook book = Cookbook.of(model, Recipes.ALL);

    @AfterEach
    void close() {
        tape.close();
    }

    private static Recipe recipe(String name) {
        return Recipes.ALL.stream().filter(r -> r.name().equals(name)).findFirst().orElseThrow();
    }

    @Test
    void aConditionIsAlwaysKept() {
        var found = book.find("dinner without meat", 8, 0, Cookbook.withoutMeat());
        assertEquals(6, found.size());
        found.forEach(h -> assertFalse(recipe(h.name()).meat(), h.name()));
    }

    @Test
    void theTimeIsKept() {
        var found = book.find("seafood", 8, 0, Cookbook.readyIn(20));
        assertEquals(3, found.size());
        found.forEach(h -> assertTrue(recipe(h.name()).minutes() <= 20, h.name()));
    }

    @Test
    void theLimitKeepsStrangersOut() {
        assertEquals(List.of(), book.find("repair a bicycle", 3, 0.6));
    }

    @Test
    void theSavedBookIsTheSame(@TempDir Path folder) {
        book.save(folder.resolve("book.json"));
        assertEquals(book.find("seafood", 8, 0), Cookbook.load(model, folder.resolve("book.json")).find("seafood", 8, 0));
    }
}
