package course.callingamodel;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import dev.langchain4j.data.message.AiMessage;
import dev.langchain4j.data.message.ChatMessage;
import dev.langchain4j.data.message.SystemMessage;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.chat.request.ChatRequest;
import dev.langchain4j.model.chat.response.ChatResponse;
import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;

/** The shop, tested with a pretended model that notes what it was sent. */
class ShopTest {

    private final List<List<ChatMessage>> sent = new ArrayList<>();
    private final ChatModel pretend = new ChatModel() {
        @Override
        public ChatResponse chat(ChatRequest request) {
            sent.add(request.messages());
            return ChatResponse.builder().aiMessage(AiMessage.from("fine")).build();
        }
    };

    @Test
    void theRulesAreAlwaysFirst() {
        assertEquals("fine", Shop.clerk(pretend).answer("olga", "Hello"));
        assertTrue(sent.getFirst().getFirst() instanceof SystemMessage);
        assertEquals(2, sent.getFirst().size());
    }

    @Test
    void everyCustomerHasAMemoryOfTheirOwn() {
        Clerk clerk = Shop.clerk(pretend);
        clerk.answer("olga", "one");
        clerk.answer("ben", "two");
        clerk.answer("olga", "three");
        assertEquals(List.of(2, 2, 4), sent.stream().map(List::size).toList());
    }

    @Test
    void theMemoryHasALimit() {
        Clerk clerk = Shop.clerk(pretend);
        for (int i = 0; i < 20; i++) {
            clerk.answer("olga", "question " + i);
        }
        assertEquals(1 + 10, sent.getLast().size(), "the rules, and ten messages");
        assertTrue(sent.getLast().getFirst() instanceof SystemMessage, "the rules are never forgotten");
    }

    @Test
    void thePageNeedsNoModel() {
        assertEquals("Our helper says: hello olga", Demo.page((customer, question) -> "hello " + customer, "olga"));
    }
}
