package course.embeddingsinsidejava;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import dev.langchain4j.model.embedding.EmbeddingModel;
import dev.langchain4j.model.embedding.onnx.allminilml6v2.AllMiniLmL6V2EmbeddingModel;
import dev.langchain4j.store.embedding.CosineSimilarity;
import org.junit.jupiter.api.Test;

/** The real model, inside the test. Nothing is recorded or pretended here. */
class CookbookTest {

    private static final EmbeddingModel MODEL = new AllMiniLmL6V2EmbeddingModel();

    @Test
    void findsByMeaning() {
        var book = new Cookbook(MODEL, Recipes.ALL);
        assertEquals("Grilled trout", book.find("seafood", 1).getFirst().recipe().name());
        assertEquals("Chocolate cake", book.find("a dessert for a birthday", 1).getFirst().recipe().name());
    }

    @Test
    void theSameTextHasTheSamePlace() {
        assertEquals(1, CosineSimilarity.between(MODEL.embed("soup").content(), MODEL.embed("soup").content()), 1e-6);
        assertEquals(384, MODEL.dimension());
    }

    @Test
    void stewIsNearerToSoupThanABicycle() {
        var soup = MODEL.embed("soup").content();
        assertTrue(CosineSimilarity.between(soup, MODEL.embed("stew").content()) > CosineSimilarity.between(soup, MODEL.embed("bicycle").content()));
    }
}
