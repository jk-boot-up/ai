package course.toolprotocol;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import java.io.IOException;
import java.util.List;
import java.util.Map;
import org.junit.jupiter.api.Test;

/** The messages of the protocol, and a real conversation with the other program. */
class ServerTest {

    private static JsonNode answer(String message) throws IOException {
        return new ObjectMapper().readTree(Server.answer(message));
    }

    @Test
    void theAnswerBelongsToTheQuestion() throws IOException {
        assertEquals(7, answer("{\"jsonrpc\":\"2.0\",\"id\":7,\"method\":\"ping\"}").get("id").asInt());
        assertEquals("a", answer("{\"jsonrpc\":\"2.0\",\"id\":\"a\",\"method\":\"ping\"}").get("id").asText());
    }

    @Test
    void aNotificationGetsNoAnswer() throws IOException {
        assertNull(Server.answer("{\"jsonrpc\":\"2.0\",\"method\":\"notifications/initialized\"}"));
    }

    @Test
    void mistakesHaveNumbers() throws IOException {
        assertEquals(-32700, answer("hello?").at("/error/code").asInt());
        assertEquals(-32601, answer("{\"id\":1,\"method\":\"dance\"}").at("/error/code").asInt());
        assertEquals(-32602, answer("{\"id\":1,\"method\":\"tools/call\",\"params\":{\"name\":\"burn_book\"}}").at("/error/code").asInt());
    }

    @Test
    void aWrongInputIsAResultThatTheModelCanRead() throws IOException {
        JsonNode result = answer("{\"id\":1,\"method\":\"tools/call\",\"params\":{\"name\":\"find_book\",\"arguments\":{\"word\":5}}}").get("result");
        assertTrue(result.get("isError").asBoolean());
        assertEquals("word is missing", result.at("/content/0/text").asText());
    }

    @Test
    void twoProgramsTalkToEachOther() throws IOException {
        try (var client = new Client(Demo.LIBRARY, text -> { })) {
            assertEquals(1, client.tools().size());
            assertEquals("The Last Lighthouse by M. Duval, on the shelf", client.call("find_book", Map.of("word", "LIGHT")));
            assertThrows(IOException.class, () -> client.call("burn_book", Map.of()));
            assertEquals("no book found", client.call("find_book", Map.of("word", "dragon")), "still alive after an error");
        }
    }

    @Test
    void aServerThatIsGoneIsNoticed() {
        assertThrows(IOException.class, () -> new Client(List.of("/usr/bin/true"), text -> { }));
    }
}
