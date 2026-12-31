package course.answersfromdocuments;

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

/** Both models on this computer: one knows the map of meanings, and the other one writes. */
public class Ollama implements AutoCloseable {

    private static final ObjectMapper JSON = new ObjectMapper();

    private final HttpClient client = HttpClient.newHttpClient();
    private final String address;

    public Ollama(String address) {
        this.address = address;
    }

    public float[][] places(List<String> texts) throws IOException, InterruptedException {
        return JSON.treeToValue(post("/api/embed", Map.of("model", "all-minilm", "input", texts)).get("embeddings"), float[][].class);
    }

    public String write(String rules, String question) throws IOException, InterruptedException {
        return post("/api/chat", Map.of("model", "qwen3:1.7b", "stream", false, "think", false,
                "options", Map.of("temperature", 0, "seed", 1, "num_predict", 100),
                "messages", List.of(Map.of("role", "system", "content", rules), Map.of("role", "user", "content", question)))).at("/message/content").asText().strip();
    }

    private JsonNode post(String path, Map<String, Object> body) throws IOException, InterruptedException {
        var request = HttpRequest.newBuilder(URI.create(address + path)).timeout(Duration.ofMinutes(2)).POST(BodyPublishers.ofString(JSON.writeValueAsString(body))).build();
        var response = client.send(request, BodyHandlers.ofString());
        if (response.statusCode() != 200) {
            throw new IOException("the model says " + response.statusCode() + ": " + response.body());
        }
        return JSON.readTree(response.body());
    }

    @Override
    public void close() {
        client.close();
    }
}
