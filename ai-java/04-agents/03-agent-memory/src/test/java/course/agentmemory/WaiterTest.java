package course.agentmemory;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import dev.langchain4j.data.message.AiMessage;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.chat.request.ChatRequest;
import dev.langchain4j.model.chat.response.ChatResponse;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.Map;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

/** The notes of the waiter, with a pretended model. */
class WaiterTest {

    @TempDir
    Path folder;

    private Path file;
    private String lastQuestion;

    @BeforeEach
    void freshFile() {
        file = folder.resolve("notes.json");
    }

    private Waiter waiter(String answer) throws IOException {
        var model = new ChatModel() {
            @Override
            public ChatResponse chat(ChatRequest request) {
                lastQuestion = request.messages().toString();
                return ChatResponse.builder().aiMessage(AiMessage.from(answer)).build();
            }
        };
        return new Waiter(model, model, new Notebook(file));
    }

    private static String fact(String kind, String value) {
        return "{\"facts\": [{\"kind\": \"%s\", \"value\": \"%s\"}]}".formatted(kind, value);
    }

    @Test
    void theNotesSurviveANewStart() throws IOException {
        assertTrue(waiter(fact("NAME", "Mara")).listen("table 4", "I am Mara."));
        assertEquals(Map.of("name", "Mara"), new Notebook(file).about("table 4"));
        assertEquals(Map.of(), new Notebook(file).about("table 7"), "the other guest is a stranger");
    }

    @Test
    void anAllergyIsNeverReplaced() throws IOException {
        waiter(fact("ALLERGY", "nuts")).listen("table 4", "I am allergic to nuts.");
        waiter(fact("ALLERGY", "coffee")).listen("table 4", "I drink coffee now.");
        waiter(fact("ALLERGY", "nuts")).listen("table 4", "No nuts, please!");
        assertEquals("nuts, coffee", new Notebook(file).about("table 4").get("allergy"));
    }

    @Test
    void aDrinkIsReplaced() throws IOException {
        waiter(fact("FAVOURITE_DRINK", "tea")).listen("table 4", "I love tea.");
        waiter(fact("FAVOURITE_DRINK", "coffee")).listen("table 4", "I drink coffee now.");
        assertEquals("coffee", new Notebook(file).about("table 4").get("favourite drink"));
    }

    @Test
    void inventedFactsAreNotWrittenDown() throws IOException {
        assertFalse(waiter(fact("NAME", "Peter")).listen("table 4", "Is it going to rain?"));
        assertFalse(waiter("{\"facts\": []}").listen("table 4", "Is it going to rain?"));
        assertFalse(Files.exists(file));
    }

    @Test
    void theNotesAreReadBeforeEachAnswer() throws IOException {
        new Notebook(file).note("table 4", "allergy", "nuts");
        waiter("Take the apple cake.").answer("table 4", "Which cake?");
        assertTrue(lastQuestion.contains("allergy: nuts"));
        waiter("Hello!").answer("table 7", "Which cake?");
        assertFalse(lastQuestion.contains("allergy"), "nothing about other guests");
    }

    @Test
    void aDangerousCakeIsNotEvenOnTheCard() throws IOException {
        new Notebook(file).note("table 4", "allergy", "nuts, apple");
        waiter("Take the lemon cake.").answer("table 4", "Which cake?");
        assertTrue(lastQuestion.contains("lemon cake"));
        for (String wrong : List.of("apple cake", "nut cake", "carrot cake")) {
            assertFalse(lastQuestion.contains(wrong), wrong);
        }
        assertEquals(List.of("coffee", "tea", "lemonade"), Card.safeFor(List.of("Eggs")));
    }

    @Test
    void forgottenIsForgotten() throws IOException {
        new Notebook(file).note("table 4", "name", "Mara");
        new Notebook(file).forget("table 4");
        assertFalse(Files.readString(file).contains("Mara"));
    }
}
