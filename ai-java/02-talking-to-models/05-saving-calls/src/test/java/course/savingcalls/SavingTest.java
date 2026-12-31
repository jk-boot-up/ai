package course.savingcalls;

import static org.junit.jupiter.api.Assertions.assertEquals;

import dev.langchain4j.data.embedding.Embedding;
import dev.langchain4j.data.segment.TextSegment;
import dev.langchain4j.model.embedding.EmbeddingModel;
import dev.langchain4j.model.output.Response;
import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;

/** Both memories, with a pretended model that notes when it is asked. */
class SavingTest {

    private final List<String> asked = new ArrayList<>();
    private final Answers model = question -> {
        asked.add(question);
        return "answer to " + question;
    };

    /** A tiny map of meanings: only the number of a's and b's counts. */
    private final EmbeddingModel map = new EmbeddingModel() {
        @Override
        public Response<List<Embedding>> embedAll(List<TextSegment> texts) {
            return Response.from(texts.stream().map(t -> Embedding.from(new float[] {count(t.text(), 'a'), count(t.text(), 'b')})).toList());
        }

        private static float count(String text, char c) {
            return text.chars().filter(x -> x == c).count();
        }
    };

    @Test
    void asksOnlyOnce() {
        var memory = new SameQuestion(model, 10);
        assertEquals("answer to Open?", memory.to("Open?"));
        assertEquals("answer to Open?", memory.to("  open "));
        assertEquals(List.of("Open?"), asked);
        assertEquals(1, memory.saved());
    }

    @Test
    void lettersOfOtherLanguagesCount() {
        assertEquals("größe 5", SameQuestion.plain(" Größe: 5?"));
    }

    @Test
    void forgetsWhatWasNotNeededForLongest() {
        var memory = new SameQuestion(model, 2);
        memory.to("one");
        memory.to("two");
        memory.to("one");
        memory.to("three");
        memory.to("one");
        memory.to("two");
        assertEquals(List.of("one", "two", "three", "two"), asked);
    }

    @Test
    void nearEnoughIsAnswered() {
        var memory = new SimilarQuestion(model, map, 0.9);
        memory.to("aab");
        assertEquals("answer to aab", memory.to("aaaabb"));
        assertEquals("answer to b", memory.to("b"));
        assertEquals(List.of("aab", "b"), asked);
        assertEquals(1, memory.saved());
    }
}
