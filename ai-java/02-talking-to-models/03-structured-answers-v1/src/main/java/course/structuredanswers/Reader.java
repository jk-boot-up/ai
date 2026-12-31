package course.structuredanswers;

import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.json.JsonMapper;
import com.fasterxml.jackson.databind.node.ObjectNode;
import com.fasterxml.jackson.datatype.jsr310.JavaTimeModule;
import java.io.IOException;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpRequest.BodyPublishers;
import java.net.http.HttpResponse.BodyHandlers;
import java.time.Duration;
import java.util.List;
import java.util.Map;

/** Reads an invoice out of a mail. The model has to fill in a form, and cannot write anything else. */
public class Reader implements AutoCloseable {

    private static final ObjectMapper JSON = JsonMapper.builder()
            .addModule(new JavaTimeModule())
            .enable(DeserializationFeature.USE_BIG_DECIMAL_FOR_FLOATS)         // money is never a double
            .enable(DeserializationFeature.FAIL_ON_NULL_FOR_PRIMITIVES)
            .build();

    /** The form, as a JSON schema: which fields there are, and of which kind. */
    static final String FORM = """
            {"type": "object",
             "properties": {
               "seller": {"type": "string"},
               "date": {"type": ["string", "null"], "format": "date"},
               "items": {"type": "array", "items": {"type": "object",
                 "properties": {"name": {"type": "string"}, "count": {"type": "integer"}, "price": {"type": "number"}},
                 "required": ["name", "count", "price"]}},
               "total": {"type": "number"}},
             "required": ["seller", "date", "items", "total"]}""";

    private static final String TASK = "Read the invoice out of the mail. price is the price of one piece. Write the date like 2026-01-31. If there is no date in the mail, write null.";

    private final HttpClient client = HttpClient.newHttpClient();
    private final URI address;

    public Reader(String address) {
        this.address = URI.create(address + "/api/chat");
    }

    /** Asks the model, with or without the form, and returns its text as it came. */
    String ask(String task, String mail, boolean withForm) throws IOException, InterruptedException {
        ObjectNode body = JSON.valueToTree(Map.of(
                "model", "qwen3:1.7b", "stream", false, "think", false,
                "options", Map.of("temperature", 0, "seed", 1, "num_predict", 300),
                "messages", List.of(Map.of("role", "system", "content", task), Map.of("role", "user", "content", mail))));
        if (withForm) {
            body.set("format", JSON.readTree(FORM));
        }
        var request = HttpRequest.newBuilder(address).timeout(Duration.ofMinutes(2)).POST(BodyPublishers.ofString(JSON.writeValueAsString(body))).build();
        JsonNode answer = JSON.readTree(client.send(request, BodyHandlers.ofString()).body());
        return answer.at("/message/content").asText().strip();
    }

    /** The invoice as a Java record. */
    public Invoice read(String mail) throws IOException, InterruptedException {
        return JSON.readValue(ask(TASK, mail, true), Invoice.class);
    }

    @Override
    public void close() {
        client.close();
    }
}
