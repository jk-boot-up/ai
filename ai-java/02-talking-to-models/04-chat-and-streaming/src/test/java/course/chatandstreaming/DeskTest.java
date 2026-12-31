package course.chatandstreaming;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import dev.langchain4j.data.message.AiMessage;
import dev.langchain4j.data.message.SystemMessage;
import dev.langchain4j.data.message.UserMessage;
import dev.langchain4j.model.chat.StreamingChatModel;
import dev.langchain4j.model.chat.request.ChatRequest;
import dev.langchain4j.model.chat.response.ChatResponse;
import dev.langchain4j.model.chat.response.StreamingChatResponseHandler;
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.CompletionException;
import org.junit.jupiter.api.Test;

/** The memory and the desk, with a pretended model that speaks in pieces. */
class DeskTest {

    private static StreamingChatModel says(String... pieces) {
        return new StreamingChatModel() {
            @Override
            public void chat(ChatRequest request, StreamingChatResponseHandler handler) {
                for (String piece : pieces) {
                    handler.onPartialResponse(piece);
                }
                handler.onCompleteResponse(ChatResponse.builder().aiMessage(AiMessage.from(String.join("", pieces))).build());
            }
        };
    }

    @Test
    void handsOverEachPiece() {
        var memory = new ShortMemory("rules", 10, text -> "");
        var seen = new ArrayList<String>();
        new Desk(says("Good ", "morning"), memory).ask("Hi", seen::add);
        assertEquals(List.of("Good ", "morning"), seen);
        assertEquals(AiMessage.from("Good morning"), memory.messages().getLast(), "the whole answer is remembered");
    }

    @Test
    void aBrokenStreamIsAnError() {
        StreamingChatModel broken = new StreamingChatModel() {
            @Override
            public void chat(ChatRequest request, StreamingChatResponseHandler handler) {
                handler.onPartialResponse("Good ");
                handler.onError(new IllegalStateException("line cut"));
            }
        };
        var desk = new Desk(broken, new ShortMemory("rules", 10, text -> ""));
        assertThrows(CompletionException.class, () -> desk.ask("Hi", piece -> { }));
    }

    @Test
    void oldThingsBecomeANote() {
        var memory = new ShortMemory("rules", 2, text -> "[" + text + "]");
        for (String word : List.of("one", "two", "three")) {
            memory.add(UserMessage.from(word));
            memory.add(AiMessage.from("answer " + word));
        }
        assertEquals("[Known so far: [The customer says: one]\nThe customer says: two]", memory.note());
        assertEquals(3, memory.messages().size(), "the rules, one question, one answer");
        assertTrue(((SystemMessage) memory.messages().getFirst()).text().startsWith("rules\n"));
    }
}
