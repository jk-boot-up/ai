package course.answersfromdocuments;

import course.answersfromdocuments.Handbook.Page;
import java.util.List;
import java.util.Map;
import org.springframework.ai.chat.client.ChatClient;
import org.springframework.ai.chat.client.advisor.vectorstore.QuestionAnswerAdvisor;
import org.springframework.ai.chat.prompt.PromptTemplate;
import org.springframework.ai.document.Document;
import org.springframework.ai.ollama.OllamaChatModel;
import org.springframework.ai.ollama.OllamaEmbeddingModel;
import org.springframework.ai.ollama.api.OllamaApi;
import org.springframework.ai.ollama.api.OllamaChatOptions;
import org.springframework.ai.ollama.api.OllamaEmbeddingOptions;
import org.springframework.ai.vectorstore.SearchRequest;
import org.springframework.ai.vectorstore.SimpleVectorStore;
import org.springframework.ai.vectorstore.VectorStore;

/** Puts the parts together, which Spring Boot would normally do. */
public final class Library {

    /** An answer, and the pages that were read for it. */
    public record Answer(String text, List<Integer> pages) {
    }

    private static final String RULES = """
            You answer questions of the staff. Use only the pages of the handbook, and answer in one short sentence.
            If the answer is not on these pages, write exactly: The handbook says nothing about that.""";

    /** The pages first, then the question. The names in brackets are filled in by Spring AI. */
    private static final PromptTemplate ORDER = new PromptTemplate("""
            Pages of the handbook:
            {question_answer_context}

            Question: {query}""");

    private static final SearchRequest NEAR = SearchRequest.builder().topK(2).similarityThreshold(0.2).build();

    private Library() {
    }

    static VectorStore store(String address, List<Page> pages) {
        var map = OllamaEmbeddingModel.builder().ollamaApi(OllamaApi.builder().baseUrl(address).build())
                .options(OllamaEmbeddingOptions.builder().model("all-minilm").build()).build();
        var store = SimpleVectorStore.builder(map).build();
        store.add(pages.stream().map(p -> new Document("page-" + p.number(), "Page %d, %s: %s".formatted(p.number(), p.title(), p.text()),
                Map.of("page", p.number(), "readers", p.readers()))).toList());
        return store;
    }

    /** The ready-made way: an advisor looks up, and puts the pages into the message of the customer. */
    static ChatClient plugged(String address, VectorStore store) {
        var lookUp = QuestionAnswerAdvisor.builder(store).promptTemplate(ORDER).searchRequest(NEAR).build();
        return ChatClient.builder(model(address)).defaultSystem(RULES).defaultAdvisors(lookUp).build();
    }

    /** Our own way: a small advisor puts the pages next to the rules, and leaves the question alone. */
    static ChatClient careful(String address, VectorStore store) {
        return ChatClient.builder(model(address)).defaultSystem(RULES).defaultAdvisors(new PagesNextToRules(store, NEAR)).build();
    }

    private static OllamaChatModel model(String address) {
        return OllamaChatModel.builder().ollamaApi(OllamaApi.builder().baseUrl(address).build())
                .options(OllamaChatOptions.builder().model("qwen3:1.7b").temperature(0.0).seed(1).numPredict(100).disableThinking().build()).build();
    }

    /** Managers may read everything, and everybody else only the common pages. */
    static Answer ask(ChatClient assistant, String question, boolean manager) {
        var response = assistant.prompt().user(question)
                .advisors(a -> {
                    if (!manager) {
                        a.param(QuestionAnswerAdvisor.FILTER_EXPRESSION, "readers == 'all'");
                    }
                }).call().chatClientResponse();
        var pages = (List<?>) response.context().get(QuestionAnswerAdvisor.RETRIEVED_DOCUMENTS);
        return new Answer(response.chatResponse().getResult().getOutput().getText().strip(),
                pages.stream().map(d -> ((Number) ((Document) d).getMetadata().get("page")).intValue()).toList());
    }
}
