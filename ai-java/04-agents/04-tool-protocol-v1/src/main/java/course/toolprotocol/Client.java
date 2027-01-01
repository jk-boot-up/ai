package course.toolprotocol;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.SerializationFeature;
import com.fasterxml.jackson.databind.node.ObjectNode;
import java.io.BufferedReader;
import java.io.IOException;
import java.io.Writer;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.Map;
import java.util.function.Consumer;

/** Starts a server as a program of its own, and talks to it. It knows nothing about libraries, only the protocol. */
public class Client implements AutoCloseable {

    private static final ObjectMapper JSON = new ObjectMapper().configure(SerializationFeature.ORDER_MAP_ENTRIES_BY_KEYS, true);

    private final Process server;
    private final BufferedReader in;
    private final Writer out;
    private final Consumer<String> log;
    private int number;

    public Client(List<String> command, Consumer<String> log) throws IOException {
        this.log = log;
        server = new ProcessBuilder(command).redirectError(ProcessBuilder.Redirect.DISCARD).start();
        in = server.inputReader(StandardCharsets.UTF_8);
        out = server.outputWriter(StandardCharsets.UTF_8);
        ask("initialize", Map.of("protocolVersion", Server.PROTOCOL, "capabilities", Map.of(), "clientInfo", Map.of("name", "course", "version", "1")));
        send(JSON.createObjectNode().put("jsonrpc", "2.0").put("method", "notifications/initialized"));
    }

    /** Which tools the server has. */
    public List<String> tools() throws IOException {
        return ask("tools/list", Map.of()).get("tools").valueStream().map(t -> t.get("name").asText() + ": " + t.get("description").asText()).toList();
    }

    public String call(String tool, Map<String, Object> arguments) throws IOException {
        return ask("tools/call", Map.of("name", tool, "arguments", arguments)).at("/content/0/text").asText();
    }

    private JsonNode ask(String method, Object params) throws IOException {
        int id = ++number;
        ObjectNode message = JSON.createObjectNode().put("jsonrpc", "2.0").put("id", id).put("method", method);
        message.set("params", JSON.valueToTree(params));
        send(message);
        String line = in.readLine();
        if (line == null) {
            throw new IOException("the server is gone");
        }
        log.accept("<- " + line);
        JsonNode answer = JSON.readTree(line);
        if (answer.path("id").asInt() != id) {
            throw new IOException("an answer to another question: " + line);
        }
        if (answer.has("error")) {
            throw new IOException(answer.at("/error/message").asText());
        }
        return answer.get("result");
    }

    private void send(ObjectNode message) throws IOException {
        String line = JSON.writeValueAsString(message);
        log.accept("-> " + line);
        out.write(line + "\n");
        out.flush();
    }

    @Override
    public void close() throws IOException {
        out.close();                                     // the server notices that nobody is there any more, and ends by itself
        in.close();
        server.destroy();
    }
}
