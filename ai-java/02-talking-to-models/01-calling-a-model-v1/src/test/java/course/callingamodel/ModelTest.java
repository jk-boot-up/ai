package course.callingamodel;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.sun.net.httpserver.HttpServer;
import course.callingamodel.Model.Message;
import java.io.IOException;
import java.net.InetAddress;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.concurrent.atomic.AtomicReference;
import org.junit.jupiter.api.Test;

/** The way over the wire, tested with a pretended model that always gives the same answer. */
class ModelTest {

    private final AtomicReference<String> sent = new AtomicReference<>();

    private HttpServer pretend(int status, String answer) throws IOException {
        var server = HttpServer.create(new InetSocketAddress(InetAddress.getLoopbackAddress(), 0), 0);
        server.createContext("/api/chat", call -> {
            sent.set(new String(call.getRequestBody().readAllBytes(), StandardCharsets.UTF_8));
            byte[] body = answer.getBytes(StandardCharsets.UTF_8);
            call.sendResponseHeaders(status, body.length);
            call.getResponseBody().write(body);
            call.close();
        });
        server.start();
        return server;
    }

    private static Model at(HttpServer server) {
        return new Model("http://localhost:" + server.getAddress().getPort(), "tiny");
    }

    @Test
    void readsTextAndPieces() throws Exception {
        var server = pretend(200, "{\"message\":{\"content\":\" Hello! \"},\"prompt_eval_count\":7,\"eval_count\":2}");
        try (var model = at(server)) {
            assertEquals(new Model.Answer("Hello!", 7, 2), model.ask(List.of(new Message("user", "Hi"))));
        } finally {
            server.stop(0);
        }
    }

    @Test
    void sendsTheWholeConversation() throws Exception {
        var server = pretend(200, "{\"message\":{\"content\":\"x\"}}");
        try (var model = at(server)) {
            model.ask(List.of(new Message("system", "Be \"brief\""), new Message("user", "Grüße")));
            assertTrue(sent.get().contains("Be \\\"brief\\\""), "quotes are escaped");
            assertTrue(sent.get().contains("Grüße"));
            assertTrue(sent.get().contains("\"model\":\"tiny\""));
        } finally {
            server.stop(0);
        }
    }

    @Test
    void anErrorIsAnException() throws Exception {
        var server = pretend(404, "{\"error\":\"not found\"}");
        try (var model = at(server)) {
            var problem = assertThrows(IOException.class, () -> model.ask(List.of(new Message("user", "Hi"))));
            assertEquals("the model says 404: not found", problem.getMessage());
        } finally {
            server.stop(0);
        }
    }

    @Test
    void nobodyAtHome() throws Exception {
        var server = pretend(200, "");
        server.stop(0);
        try (var model = at(server)) {
            assertThrows(IOException.class, () -> model.ask(List.of(new Message("user", "Hi"))));
        }
    }
}
