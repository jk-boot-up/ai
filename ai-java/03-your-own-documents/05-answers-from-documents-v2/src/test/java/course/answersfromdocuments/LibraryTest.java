package course.answersfromdocuments;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import course.tape.Tape;
import dev.langchain4j.data.message.AiMessage;
import dev.langchain4j.data.message.UserMessage;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.chat.request.ChatRequest;
import dev.langchain4j.model.chat.response.ChatResponse;
import dev.langchain4j.model.ollama.OllamaEmbeddingModel;
import dev.langchain4j.rag.content.retriever.ContentRetriever;
import dev.langchain4j.rag.query.Query;
import java.util.List;
import java.util.concurrent.atomic.AtomicReference;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.Test;

/** The search with recorded places, and a pretended model that keeps what it was given. */
class LibraryTest {

    private final Tape tape = Tape.open();
    private final ContentRetriever search = Library.search(OllamaEmbeddingModel.builder().baseUrl(tape.url()).modelName("all-minilm").build(), Handbook.PAGES);
    private final AtomicReference<String> read = new AtomicReference<>();
    private final ChatModel pretend = new ChatModel() {
        @Override
        public ChatResponse chat(ChatRequest request) {
            read.set(((UserMessage) request.messages().getLast()).singleText());
            return ChatResponse.builder().aiMessage(AiMessage.from("fine")).build();
        }
    };

    @AfterEach
    void close() {
        tape.close();
    }

    @Test
    void thePagesComeBeforeTheQuestion() {
        Library.careful(pretend, search).ask("Can I bring my dog?");
        assertTrue(read.get().startsWith("Pages of the handbook:\nPage 20, Dogs"), read.get());
        assertTrue(read.get().endsWith("Question: Can I bring my dog?"), read.get());
    }

    @Test
    void theSourcesComeAlong() {
        assertEquals(List.of(20), Library.pages(Library.careful(pretend, search).ask("Can I bring my dog?").sources()));
    }

    @Test
    void withoutAPageTheModelIsNotAsked() {
        assertEquals(Library.NOTHING, Library.answer(Library.careful(pretend, search), search, Demo.FRANCE));
        assertEquals(null, read.get());
        assertEquals("fine", Library.answer(Library.careful(pretend, search), search, "Can I bring my dog?"));
    }

    @Test
    void aStrangeQuestionFindsNothing() {
        assertEquals(List.of(), search.retrieve(Query.from(Demo.FRANCE)));
    }
}
