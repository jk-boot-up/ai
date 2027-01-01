package course.tooluse;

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
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.function.Consumer;

/** Answers questions, and may ask for the methods of a Java program. The model only asks. This class decides, and calls. */
public class Helper implements AutoCloseable {

    private static final ObjectMapper JSON = new ObjectMapper();
    private static final String RULES = "You help in a garden shop. Use the tools for everything about stock and prices. Answer in one short sentence.";

    private final HttpClient client = HttpClient.newHttpClient();
    private final URI address;
    private final List<Tool> tools;
    private final boolean think;
    private final Consumer<String> log;

    public Helper(String address, List<Tool> tools, boolean think, Consumer<String> log) {
        this.address = URI.create(address + "/api/chat");
        this.tools = tools;
        this.think = think;
        this.log = log;
    }

    public String ask(String question) throws IOException, InterruptedException {
        var messages = new ArrayList<Object>(List.of(Map.of("role", "system", "content", RULES), Map.of("role", "user", "content", question)));
        JsonNode message = send(messages, think);
        JsonNode wishes = message.path("tool_calls");
        if (wishes.isEmpty()) {
            return message.get("content").asText().strip();
        }
        ((ObjectNode) message).remove("thinking");
        messages.add(message);                                                   // the model has to see its own wish again
        for (JsonNode wish : wishes) {
            String name = wish.at("/function/name").asText();
            JsonNode arguments = wish.at("/function/arguments");
            String result = tools.stream().filter(t -> t.name().equals(name)).findFirst().map(t -> t.call(arguments)).orElse("error: there is no tool " + name);
            log.accept(name + " " + arguments + " -> " + result);
            messages.add(Map.of("role", "tool", "tool_name", name, "content", result));
        }
        // the hard part is done, so no more thinking: only a sentence is needed
        return send(messages, false).get("content").asText().strip();
    }

    private JsonNode send(List<Object> messages, boolean thinking) throws IOException, InterruptedException {
        String body = JSON.writeValueAsString(Map.of("model", "qwen3:1.7b", "stream", false, "think", thinking, "messages", messages,
                "tools", tools.stream().map(Tool::form).toList(), "options", Map.of("temperature", 0, "seed", 1, "num_predict", 700)));
        var request = HttpRequest.newBuilder(address).timeout(Duration.ofMinutes(2)).POST(BodyPublishers.ofString(body)).build();
        var response = client.send(request, BodyHandlers.ofString());
        if (response.statusCode() != 200) {
            throw new IOException("the model says " + response.statusCode() + ": " + response.body());
        }
        return JSON.readTree(response.body()).get("message");
    }

    @Override
    public void close() {
        client.close();
    }
}
