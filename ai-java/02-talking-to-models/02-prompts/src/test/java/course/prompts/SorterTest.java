package course.prompts;

import static org.junit.jupiter.api.Assertions.assertArrayEquals;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import course.prompts.Letters.Letter;
import dev.langchain4j.data.message.AiMessage;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.chat.request.ChatRequest;
import dev.langchain4j.model.chat.response.ChatResponse;
import java.util.List;
import org.junit.jupiter.api.Test;

/** Reading the answers of the model, and counting how many are right. */
class SorterTest {

    private static Sorter thatHears(String answer) {
        return new Sorter(new ChatModel() {
            @Override
            public ChatResponse chat(ChatRequest request) {
                return ChatResponse.builder().aiMessage(AiMessage.from(answer)).build();
            }
        }, "any");
    }

    @Test
    void isGenerousAboutTheForm() {
        assertEquals("damage", thatHears("Answer: Damage.").sort("x"));
        assertEquals("bill", thatHears(" bill\n").sort("x"));
    }

    @Test
    void doesNotGuess() {
        assertEquals("unusable", thatHears("delivery or damage").sort("x"));
        assertEquals("unusable", thatHears("I am not sure.").sort("x"));
    }

    @Test
    void countsRightAndUnusable() {
        var letters = List.of(new Letter("a", "bill"), new Letter("b", "damage"));
        assertArrayEquals(new int[] {1, 0}, thatHears("bill").test(letters));
        assertArrayEquals(new int[] {0, 2}, thatHears("hm").test(letters));
    }

    @Test
    void theExamplesAreNotInTheTest() {
        for (Letter letter : Letters.TEST) {
            assertTrue(!Demo.EXAMPLES.contains(letter.text()), "that would be cheating: " + letter.text());
        }
    }
}
