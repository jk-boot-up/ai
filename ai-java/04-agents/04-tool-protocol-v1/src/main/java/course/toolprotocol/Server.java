package course.toolprotocol;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.SerializationFeature;
import com.fasterxml.jackson.databind.node.ObjectNode;
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.Map;

/** Opens the catalogue to every assistant that speaks the Model Context Protocol. It reads one message per line, and answers with one line. */
public final class Server {

    private static final ObjectMapper JSON = new ObjectMapper().configure(SerializationFeature.ORDER_MAP_ENTRIES_BY_KEYS, true);
    static final String PROTOCOL = "2025-06-18";

    private Server() {
    }

    /** The program itself. Only messages may go to the normal output, and nothing else. */
    public static void main(String[] args) throws IOException {
        var in = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        var out = new PrintStream(System.out, true, StandardCharsets.UTF_8);
        for (String line = in.readLine(); line != null; line = in.readLine()) {
            String answer = answer(line);
            if (answer != null) {
                out.println(answer);
            }
        }
    }

    /** One message in, one message out. A notification gets no answer. */
    static String answer(String line) throws IOException {
        JsonNode message;
        try {
            message = JSON.readTree(line);
        } catch (IOException e) {
            return error(null, -32700, "this is not JSON");
        }
        JsonNode id = message.get("id");
        if (id == null) {
            return null;
        }
        return switch (message.path("method").asText()) {
            case "initialize" -> result(id, Map.of("protocolVersion", PROTOCOL, "capabilities", Map.of("tools", Map.of()), "serverInfo", Map.of("name", "town library", "version", "1")));
            case "ping" -> result(id, Map.of());
            case "tools/list" -> result(id, Map.of("tools", List.of(Map.of("name", "find_book", "description", "Finds books by a word in the title or by the author, and says whether they are on the shelf",
                    "inputSchema", Map.of("type", "object", "properties", Map.of("word", Map.of("type", "string")), "required", List.of("word"))))));
            case "tools/call" -> call(id, message.path("params"));
            default -> error(id, -32601, "unknown method " + message.path("method").asText());
        };
    }

    private static String call(JsonNode id, JsonNode params) throws IOException {
        if (!params.path("name").asText().equals("find_book")) {
            return error(id, -32602, "unknown tool " + params.path("name").asText());
        }
        JsonNode word = params.at("/arguments/word");
        boolean good = word.isTextual() && !word.asText().isBlank();
        String text = good ? Catalogue.find(word.asText()) : "word is missing";
        return result(id, Map.of("content", List.of(Map.of("type", "text", "text", text)), "isError", !good));
    }

    private static String result(JsonNode id, Object result) throws IOException {
        ObjectNode message = JSON.createObjectNode().put("jsonrpc", "2.0");
        message.set("id", id);
        message.set("result", JSON.valueToTree(result));
        return JSON.writeValueAsString(message);
    }

    private static String error(JsonNode id, int code, String text) throws IOException {
        ObjectNode message = JSON.createObjectNode().put("jsonrpc", "2.0");
        message.set("id", id);
        message.set("error", JSON.createObjectNode().put("code", code).put("message", text));
        return JSON.writeValueAsString(message);
    }
}
