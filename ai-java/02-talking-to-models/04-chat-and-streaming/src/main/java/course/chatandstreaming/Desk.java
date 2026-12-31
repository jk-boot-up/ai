package course.chatandstreaming;

import dev.langchain4j.data.message.AiMessage;
import dev.langchain4j.data.message.UserMessage;
import dev.langchain4j.model.chat.StreamingChatModel;
import dev.langchain4j.model.chat.request.ChatRequest;
import dev.langchain4j.model.chat.response.ChatResponse;
import dev.langchain4j.model.chat.response.StreamingChatResponseHandler;
import java.util.concurrent.CompletableFuture;
import java.util.function.Consumer;

/** A travel desk that answers word by word, and keeps the conversation in its memory. */
public class Desk {

    private final StreamingChatModel model;
    private final ShortMemory memory;

    public Desk(StreamingChatModel model, ShortMemory memory) {
        this.model = model;
        this.memory = memory;
    }

    /** Hands over every piece as soon as it arrives. The result is there when the answer is complete. */
    public ChatResponse ask(String question, Consumer<String> show) {
        memory.add(UserMessage.from(question));
        var done = new CompletableFuture<ChatResponse>();
        model.chat(ChatRequest.builder().messages(memory.messages()).build(), new StreamingChatResponseHandler() {
            @Override
            public void onPartialResponse(String piece) {
                show.accept(piece);
            }

            @Override
            public void onCompleteResponse(ChatResponse response) {
                done.complete(response);
            }

            @Override
            public void onError(Throwable error) {
                done.completeExceptionally(error);
            }
        });
        ChatResponse response = done.join();
        memory.add(AiMessage.from(response.aiMessage().text()));
        return response;
    }
}
