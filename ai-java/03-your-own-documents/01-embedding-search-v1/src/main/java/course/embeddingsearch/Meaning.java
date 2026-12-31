package course.embeddingsearch;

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

/** Asks a small model where a text lies on the map of meanings. */
public class Meaning implements AutoCloseable {

    private static final ObjectMapper JSON = new ObjectMapper();

    private final HttpClient client = HttpClient.newHttpClient();
    private final URI address;

    public Meaning(String address) {
        this.address = URI.create(address + "/api/embed");
    }

    /** One list of numbers for each text. All texts travel in a single call. */
    public List<float[]> of(List<String> texts) throws IOException, InterruptedException {
        String body = JSON.writeValueAsString(Map.of("model", "all-minilm", "input", texts));
        var request = HttpRequest.newBuilder(address).timeout(Duration.ofMinutes(1)).POST(BodyPublishers.ofString(body)).build();
        var response = client.send(request, BodyHandlers.ofString());
        if (response.statusCode() != 200) {
            throw new IOException("the model says " + response.statusCode() + ": " + response.body());
        }
        JsonNode lists = JSON.readTree(response.body()).get("embeddings");
        return List.of(JSON.treeToValue(lists, float[][].class));
    }

    /** How much two lists point in the same direction: 1 is the same, 0 has nothing to do with each other. */
    static double similarity(float[] a, float[] b) {
        double product = 0, lengthA = 0, lengthB = 0;
        for (int i = 0; i < a.length; i++) {
            product += a[i] * b[i];
            lengthA += a[i] * a[i];
            lengthB += b[i] * b[i];
        }
        return product / Math.sqrt(lengthA * lengthB);
    }

    @Override
    public void close() {
        client.close();
    }
}
