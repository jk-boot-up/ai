package course.callingamodel;

import org.springframework.ai.chat.client.ChatClient;
import org.springframework.ai.ollama.OllamaChatModel;
import org.springframework.ai.ollama.api.OllamaApi;
import org.springframework.ai.ollama.api.OllamaChatOptions;
import org.springframework.ai.session.DefaultSessionService;
import org.springframework.ai.session.InMemorySessionRepository;
import org.springframework.ai.session.advisor.SessionAdvisors;

/** The parts that Spring Boot would normally put together from a few lines of configuration. */
public final class Shop {

    private Shop() {
    }

    public static OllamaChatModel model(String address, String name) {
        return OllamaChatModel.builder()
                .ollamaApi(OllamaApi.builder().baseUrl(address).build())
                .options(OllamaChatOptions.builder().model(name).temperature(0.0).seed(1).disableThinking().build())
                .build();
    }

    /** A client that always sends the rules, and remembers each conversation. */
    public static ChatClient clerk(OllamaChatModel model) {
        var sessions = DefaultSessionService.builder().sessionRepository(InMemorySessionRepository.builder().build()).build();
        return ChatClient.builder(model)
                .defaultSystem("You are the helper of a small bookshop. Answer in one short sentence.")
                .defaultAdvisors(SessionAdvisors.builder(sessions).build())
                .build();
    }
}
