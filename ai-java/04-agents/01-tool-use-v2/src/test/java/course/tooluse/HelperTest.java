package course.tooluse;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import dev.langchain4j.agent.tool.ToolExecutionRequest;
import dev.langchain4j.agent.tool.ToolSpecifications;
import dev.langchain4j.data.message.AiMessage;
import dev.langchain4j.data.message.ToolExecutionResultMessage;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.chat.request.ChatRequest;
import dev.langchain4j.model.chat.response.ChatResponse;
import java.util.List;
import org.junit.jupiter.api.Test;

/** The library calls the methods, and a pretended model asks for them. */
class HelperTest {

    private static final AiMessage WISH = AiMessage.from(ToolExecutionRequest.builder().id("1").name("bill").arguments("{\"lines\": [{\"article\": \"WHEELBARROW\", \"pieces\": 2}, {\"article\": \"RAKE\", \"pieces\": 3}]}").build());

    private final ShopTools tools = new ShopTools(new Stock());

    @Test
    void theMethodIsReallyCalled() {
        ChatModel model = new ChatModel() {
            @Override
            public ChatResponse chat(ChatRequest request) {
                boolean done = request.messages().getLast() instanceof ToolExecutionResultMessage;
                return ChatResponse.builder().aiMessage(done ? AiMessage.from("It costs " + ((ToolExecutionResultMessage) request.messages().getLast()).text()) : WISH).build();
            }
        };
        assertEquals("It costs 2 x wheelbarrow, 3 x rake: 213.50 euros in total", Demo.helper(model, tools).ask("Two wheelbarrows and three rakes?"));
        assertEquals(List.of("bill 2 x wheelbarrow, 3 x rake -> 2 x wheelbarrow, 3 x rake: 213.50 euros in total"), tools.calls());
    }

    @Test
    void aModelThatNeverStopsIsStopped() {
        ChatModel model = new ChatModel() {
            @Override
            public ChatResponse chat(ChatRequest request) {
                return ChatResponse.builder().aiMessage(WISH).build();
            }
        };
        assertThrows(RuntimeException.class, () -> Demo.helper(model, tools).ask("Two wheelbarrows and three rakes?"));
        assertTrue(tools.calls().size() <= 5);
    }

    @Test
    void theNamesOfTheParametersAreReal() {
        var bill = ToolSpecifications.toolSpecificationsFrom(ShopTools.class).stream().filter(t -> t.name().equals("bill")).findFirst().orElseThrow();
        assertEquals(List.of("lines"), bill.parameters().properties().keySet().stream().sorted().toList());
    }
}
