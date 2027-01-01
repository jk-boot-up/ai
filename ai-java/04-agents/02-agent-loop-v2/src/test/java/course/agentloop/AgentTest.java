package course.agentloop;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import dev.langchain4j.agent.tool.ToolExecutionRequest;
import dev.langchain4j.data.message.AiMessage;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.chat.request.ChatRequest;
import dev.langchain4j.model.chat.response.ChatResponse;
import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;

/** The loop of the library with a pretended model that follows a script. */
class AgentTest {

    private final Shop shop = new Shop();
    private final List<String> log = new ArrayList<>();

    private static AiMessage wish(String tool, String lamp) {
        return AiMessage.from(ToolExecutionRequest.builder().id("1").name(tool).arguments("{\"article\": \"" + lamp + "\"}").build());
    }

    private String work(int most, AiMessage... script) {
        var steps = new ArrayList<>(List.of(script));
        ChatModel model = new ChatModel() {
            @Override
            public ChatResponse chat(ChatRequest request) {
                return ChatResponse.builder().aiMessage(steps.size() > 1 ? steps.removeFirst() : steps.getFirst()).build();
            }
        };
        return new Agent(model, new ShopTools(shop, log::add), () -> !shop.sent().isEmpty(), most, log::add).work("task", 3);
    }

    @Test
    void repairsTheOrder() {
        assertEquals("Sorry!", work(9, wish("askCustomer", "BLUE"), wish("send", "BLUE"), AiMessage.from("Sorry!")));
        assertEquals("blue lamp", shop.sent());
    }

    @Test
    void isSentBackToWork() {
        assertEquals("Now it is.", work(9, AiMessage.from("Done!"), wish("askCustomer", "BLUE"), wish("send", "BLUE"), AiMessage.from("Now it is.")));
        assertTrue(log.contains("  -> not finished yet"));
    }

    @Test
    void withoutConsentNothingIsSent() {
        work(4, wish("send", "BLUE"));
        assertEquals("", shop.sent());
    }

    @Test
    void stopsWhenItNeverEnds() {
        assertEquals("stopped, too many steps: a person has to take over", work(3, wish("stock", "RED")));
    }

    @Test
    void aBrokenLineIsNotHidden() {
        ChatModel broken = new ChatModel() {
            @Override
            public ChatResponse chat(ChatRequest request) {
                throw new IllegalStateException("line cut");
            }
        };
        assertThrows(IllegalStateException.class, () -> new Agent(broken, new ShopTools(shop, log::add), () -> false, 3, log::add).work("task", 3));
    }
}
