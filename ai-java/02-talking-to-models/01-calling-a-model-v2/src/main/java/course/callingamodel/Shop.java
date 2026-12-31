package course.callingamodel;

import dev.langchain4j.memory.chat.MessageWindowChatMemory;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.ollama.OllamaChatModel;
import dev.langchain4j.service.AiServices;
import java.time.Duration;

/** Puts the parts together: which model, and how much of a conversation it gets to see. */
public final class Shop {

    private Shop() {
    }

    /** The only place that knows which model is used. For a paid service, only this method would change. */
    public static ChatModel model(String address, String name) {
        return OllamaChatModel.builder()
                .baseUrl(address)
                .modelName(name)
                .temperature(0.0)
                .seed(1)
                .think(false)
                .timeout(Duration.ofMinutes(2))
                .maxRetries(1)
                .build();
    }

    /** A clerk who remembers the last ten messages of each customer, and never mixes them up. */
    public static Clerk clerk(ChatModel model) {
        return AiServices.builder(Clerk.class)
                .chatModel(model)
                .chatMemoryProvider(customer -> MessageWindowChatMemory.withMaxMessages(10))
                .build();
    }
}
