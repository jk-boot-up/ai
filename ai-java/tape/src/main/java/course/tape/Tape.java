package course.tape;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.SerializationFeature;
import com.fasterxml.jackson.databind.node.ArrayNode;
import com.fasterxml.jackson.databind.node.ObjectNode;
import com.sun.net.httpserver.HttpExchange;
import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.io.UncheckedIOException;
import java.net.InetAddress;
import java.net.InetSocketAddress;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse.BodyHandlers;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.HexFormat;
import java.util.Map;
import java.util.TreeMap;
import java.util.concurrent.Executors;

/**
 * Stands between a program and the model, at an address of its own on this computer.
 *
 * <p>Normally it plays back real answers that were recorded once, from the file answers.json of the project. So every demo and every test
 * runs without a model, and always says the same. With LIVE=1 it asks the real model (Ollama) for everything that is not on the tape yet,
 * and records the answer. With LIVE=new it asks for everything anew.
 */
public final class Tape implements AutoCloseable {

    private static final ObjectMapper JSON = new ObjectMapper().enable(SerializationFeature.ORDER_MAP_ENTRIES_BY_KEYS);
    private static final String OLLAMA = System.getenv().getOrDefault("OLLAMA", "http://localhost:11434");

    private final Path file;
    private final Map<String, JsonNode> answers = new TreeMap<>();
    private final HttpServer server;
    private final String live = System.getenv().getOrDefault("LIVE", "");

    private Tape(Path file) throws IOException {
        this.file = file;
        if (Files.exists(file) && !live.equals("new")) {
            JSON.readTree(file.toFile()).properties().forEach(e -> answers.put(e.getKey(), e.getValue()));
        }
        server = HttpServer.create(new InetSocketAddress(InetAddress.getLoopbackAddress(), 0), 0);
        server.createContext("/", this::answer);
        server.setExecutor(Executors.newVirtualThreadPerTaskExecutor());
        server.start();
    }

    /** Starts it with the answers of the project in this folder. */
    public static Tape open() {
        try {
            return new Tape(Path.of("answers.json"));
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    }

    /** The address to use instead of the one of Ollama. */
    public String url() {
        return "http://localhost:" + server.getAddress().getPort();
    }

    private void answer(HttpExchange call) throws IOException {
        try (call) {
            String path = call.getRequestURI().getPath();
            byte[] body = call.getRequestBody().readAllBytes();
            JsonNode found = find(path, body, call.getRequestMethod());
            byte[] text = found.get("body").asText().getBytes(StandardCharsets.UTF_8);
            call.getResponseHeaders().set("Content-Type", found.get("type").asText());
            call.sendResponseHeaders(found.get("status").asInt(), text.length);
            call.getResponseBody().write(text);
        }
    }

    private synchronized JsonNode find(String path, byte[] body, String method) throws IOException {
        String key = path + " " + fingerprint(body);
        JsonNode known = answers.get(key);
        if (known != null) {
            return known;
        }
        ObjectNode fresh = JSON.createObjectNode();
        if (live.isEmpty()) {
            return fresh.put("status", 503).put("type", "text/plain")
                    .put("body", "This question is not on the tape. Start Ollama, and run again with LIVE=1: " + new String(body, StandardCharsets.UTF_8));
        }
        try (var client = HttpClient.newHttpClient()) {
            var request = HttpRequest.newBuilder(URI.create(OLLAMA + path)).header("Content-Type", "application/json")
                    .method(method, HttpRequest.BodyPublishers.ofByteArray(body)).build();
            var response = client.send(request, BodyHandlers.ofString());
            fresh.put("status", response.statusCode()).put("type", response.headers().firstValue("Content-Type").orElse("application/json")).put("body", response.body());
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            throw new IOException(e);
        }
        answers.put(key, fresh);
        Files.writeString(file, JSON.writerWithDefaultPrettyPrinter().writeValueAsString(answers) + "\n");    // at once, so that nothing is lost
        return fresh;
    }

    /** The same question has the same fingerprint, whatever the order of its fields and of its tools. Java lists the methods of a class in any order. */
    private static String fingerprint(byte[] body) throws IOException {
        byte[] plain = body;
        if (body.length > 0) {
            JsonNode question = JSON.readTree(body);
            if (question.path("tools") instanceof ArrayNode tools && tools.size() > 1) {
                var sorted = new ArrayList<JsonNode>();
                tools.forEach(sorted::add);
                sorted.sort(Comparator.comparing(t -> t.at("/function/name").asText()));
                tools.removeAll().addAll(sorted);
            }
            plain = JSON.writeValueAsBytes(JSON.treeToValue(question, Object.class));
        }
        try {
            return HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(plain)).substring(0, 16);
        } catch (NoSuchAlgorithmException e) {
            throw new IllegalStateException(e);
        }
    }

    @Override
    public synchronized void close() {
        server.stop(0);
    }
}
