package course.agentloop;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ObjectNode;
import java.io.IOException;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpRequest.BodyPublishers;
import java.net.http.HttpResponse.BodyHandlers;
import java.time.Duration;
import java.util.List;
import java.util.Map;

/** The language model on this computer. It thinks before each step, and knows which tools there are. */
public class Model implements Agent.Mind, AutoCloseable {

    private static final ObjectMapper JSON = new ObjectMapper();
    private static final List<String> LAMPS = List.of("red lamp", "blue lamp");
    private static final List<Object> TOOLS = List.of(
            tool("order", "Look at an order: what was ordered, and the number of the parcel", "number", List.of()),
            tool("parcel", "Look where a parcel is", "number", List.of()),
            tool("stock", "How many lamps are in stock", "article", LAMPS),
            tool("ask_customer", "Offer the customer another article, and hear whether it is fine", "article", LAMPS),
            tool("send", "Send an article to the customer", "article", LAMPS));

    private final HttpClient client = HttpClient.newHttpClient();
    private final URI address;

    public Model(String address) {
        this.address = URI.create(address + "/api/chat");
    }

    private static Object tool(String name, String description, String input, List<String> choices) {
        Map<String, Object> kind = choices.isEmpty() ? Map.of("type", "string") : Map.of("type", "string", "enum", choices);
        return Map.of("type", "function", "function", Map.of("name", name, "description", description,
                "parameters", Map.of("type", "object", "properties", Map.of(input, kind), "required", List.of(input))));
    }

    @Override
    public JsonNode next(List<Object> conversation) throws IOException, InterruptedException {
        String body = JSON.writeValueAsString(Map.of("model", "qwen3:1.7b", "stream", false, "think", true, "messages", conversation, "tools", TOOLS,
                "options", Map.of("temperature", 0, "seed", 1, "num_predict", 1500)));
        var request = HttpRequest.newBuilder(address).timeout(Duration.ofMinutes(5)).POST(BodyPublishers.ofString(body)).build();
        var response = client.send(request, BodyHandlers.ofString());
        if (response.statusCode() != 200) {
            throw new IOException("the model says " + response.statusCode() + ": " + response.body());
        }
        var message = (ObjectNode) JSON.readTree(response.body()).get("message");
        message.remove("thinking");                                            // its notes are not needed any more
        return message;
    }

    @Override
    public void close() {
        client.close();
    }
}
