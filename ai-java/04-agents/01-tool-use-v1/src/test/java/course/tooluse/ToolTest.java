package course.tooluse;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.fasterxml.jackson.databind.node.JsonNodeFactory;
import com.fasterxml.jackson.databind.node.ObjectNode;
import com.sun.net.httpserver.HttpServer;
import java.net.InetAddress;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.CopyOnWriteArrayList;
import org.junit.jupiter.api.Test;

/** The tools by themselves, and the way there and back with a pretended model. */
class ToolTest {

    private final List<Tool> tools = Demo.tools(new Stock());

    private static ObjectNode wish(String article) {
        return JsonNodeFactory.instance.objectNode().put("article", article);
    }

    @Test
    void javaCalculates() {
        assertEquals("138.60 euros", tools.get(1).call(wish("watering can").put("pieces", 14)));
        assertEquals("0 pieces", tools.get(0).call(wish("spade")));
    }

    @Test
    void aStrangeWishIsRefused() {
        assertTrue(tools.get(0).call(wish("chainsaw")).startsWith("error: article"));
        assertTrue(tools.get(1).call(wish("rake")).startsWith("error: pieces"));
        assertTrue(tools.get(1).call(wish("rake").put("pieces", 2.5)).startsWith("error: pieces"));
        assertEquals("the number of pieces must be at least 1", tools.get(1).call(wish("rake").put("pieces", 0)));
    }

    @Test
    void theModelReadsTheListOfArticles() {
        assertTrue(tools.get(0).form().toString().contains("enum=[rake, spade, watering can, wheelbarrow]"));
    }

    /** The pretended model wants an unknown tool and a known one, and then says goodbye. */
    @Test
    void wishesAreFulfilledAndTheResultGoesBack() throws Exception {
        var bodies = new CopyOnWriteArrayList<String>();
        var answers = List.of("""
                {"message": {"role": "assistant", "content": "", "thinking": "hm", "tool_calls": [
                  {"function": {"name": "count", "arguments": {"article": "rake"}}}, {"function": {"name": "open_till", "arguments": {}}}]}}""",
                "{\"message\": {\"role\": \"assistant\", \"content\": \"There are 12.\"}}");
        var server = HttpServer.create(new InetSocketAddress(InetAddress.getLoopbackAddress(), 0), 0);
        server.createContext("/api/chat", call -> {
            bodies.add(new String(call.getRequestBody().readAllBytes(), StandardCharsets.UTF_8));
            byte[] body = answers.get(bodies.size() - 1).getBytes(StandardCharsets.UTF_8);
            call.sendResponseHeaders(200, body.length);
            call.getResponseBody().write(body);
            call.close();
        });
        server.start();
        var log = new ArrayList<String>();
        try (var helper = new Helper("http://localhost:" + server.getAddress().getPort(), tools, true, log::add)) {
            assertEquals("There are 12.", helper.ask("How many rakes?"));
            assertEquals(List.of("count {\"article\":\"rake\"} -> 12 pieces", "open_till {} -> error: there is no tool open_till"), log);
            assertTrue(bodies.getLast().contains("12 pieces"), "the model gets the result");
        } finally {
            server.stop(0);
        }
    }
}
