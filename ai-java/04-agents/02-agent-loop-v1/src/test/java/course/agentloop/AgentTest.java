package course.agentloop;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;

/** The loop with a pretended model that follows a script, and the shop with its own rules. */
class AgentTest {

    private static final ObjectMapper JSON = new ObjectMapper();

    private final Shop shop = new Shop();
    private final List<String> log = new ArrayList<>();
    private final List<Integer> read = new ArrayList<>();

    private static String wish(String tool, String input) {
        return "{\"role\": \"assistant\", \"tool_calls\": [{\"function\": {\"name\": \"%s\", \"arguments\": {\"x\": \"%s\"}}}]}".formatted(tool, input);
    }

    private static String says(String text) {
        return "{\"role\": \"assistant\", \"content\": \"%s\"}".formatted(text);
    }

    private String work(int most, String... script) throws Exception {
        var steps = new ArrayList<>(List.of(script));
        Agent.Mind mind = conversation -> {
            read.add(conversation.size());
            JsonNode next = JSON.readTree(steps.size() > 1 ? steps.removeFirst() : steps.getFirst());
            return next;
        };
        return new Agent(mind, Demo.tools(shop), () -> !shop.sent().isEmpty(), most, log::add).work("rules", "task");
    }

    @Test
    void worksUntilItIsReallyDone() throws Exception {
        assertEquals("Sorry, and thank you!", work(9, wish("ask_customer", "blue lamp"), wish("send", "blue lamp"), says("Sorry, and thank you!")));
        assertEquals("blue lamp", shop.sent());
        assertEquals(List.of(2, 4, 6), read, "each time, it reads everything so far");
    }

    @Test
    void aClaimIsNotEnough() throws Exception {
        assertEquals("stopped after 3 steps, a person has to take over", work(3, says("Done!")));
        assertEquals("", shop.sent());
    }

    @Test
    void anUnknownToolIsOnlyAnError() throws Exception {
        work(1, wish("refund", "1000000"));
        assertEquals("  -> error: there is no tool refund", log.getLast());
    }

    @Test
    void theShopProtectsItself() {
        assertTrue(shop.send("red lamp").startsWith("error"), "sold out");
        assertTrue(shop.send("blue lamp").startsWith("error"), "nobody has asked Ida");
        shop.askCustomer("blue lamp");
        assertTrue(shop.send("blue lamp").contains("P71"));
        assertTrue(shop.send("blue lamp").startsWith("error"), "only one replacement");
    }
}
