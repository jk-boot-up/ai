package course.callingamodel;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import java.io.IOException;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpRequest.BodyPublishers;
import java.net.http.HttpResponse.BodyHandlers;
import java.time.Duration;
import java.util.List;
import java.util.Map;

/** A language model at some address, asked with nothing but the HTTP client of Java. */
public class Model implements AutoCloseable {

    /** One message of a conversation. The role is system for the rules, user for the person, and assistant for the model. */
    public record Message(String role, String content) {
    }

    /** The text, and how many word pieces were read and written for it. */
    public record Answer(String text, int read, int written) {
    }

    private static final ObjectMapper JSON = new ObjectMapper();

    private final HttpClient client = HttpClient.newBuilder().connectTimeout(Duration.ofSeconds(5)).build();
    private final URI address;
    private final String name;

    public Model(String address, String name) {
        this.address = URI.create(address + "/api/chat");
        this.name = name;
    }

    /** What is sent: the name of the model, the whole conversation, and a few settings. */
    String question(List<Message> conversation) throws IOException {
        return JSON.writeValueAsString(Map.of(
                "model", name,
                "messages", conversation,
                "stream", false,                                     // the whole answer at once
                "think", false,                                      // no long thinking aloud first
                "options", Map.of("temperature", 0, "seed", 1)));    // the same question, the same answer
    }

    /** Sends the whole conversation, and waits for the next message. */
    public Answer ask(List<Message> conversation) throws IOException, InterruptedException {
        var request = HttpRequest.newBuilder(address)
                .timeout(Duration.ofMinutes(2))                      // a model may think for a while, but not for ever
                .header("Content-Type", "application/json")
                .POST(BodyPublishers.ofString(question(conversation)))
                .build();
        var response = client.send(request, BodyHandlers.ofString());
        JsonNode body = JSON.readTree(response.body());
        if (response.statusCode() != 200) {
            throw new IOException("the model says " + response.statusCode() + ": " + body.path("error").asText());
        }
        return new Answer(body.at("/message/content").asText().strip(), body.path("prompt_eval_count").asInt(), body.path("eval_count").asInt());
    }

    @Override
    public void close() {
        client.close();
    }
}
