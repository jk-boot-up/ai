package course.answersfromdocuments;

import course.answersfromdocuments.Handbook.Page;
import dev.langchain4j.data.document.Metadata;
import dev.langchain4j.data.segment.TextSegment;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.embedding.EmbeddingModel;
import dev.langchain4j.model.input.PromptTemplate;
import dev.langchain4j.rag.DefaultRetrievalAugmentor;
import dev.langchain4j.rag.content.Content;
import dev.langchain4j.rag.content.injector.DefaultContentInjector;
import dev.langchain4j.rag.content.retriever.ContentRetriever;
import dev.langchain4j.rag.content.retriever.EmbeddingStoreContentRetriever;
import dev.langchain4j.rag.query.Query;
import dev.langchain4j.service.AiServices;
import dev.langchain4j.store.embedding.inmemory.InMemoryEmbeddingStore;
import java.util.List;
import java.util.Map;

/** Puts the parts together: the pages, the search, and the model that writes. */
public final class Library {

    static final String NOTHING = "The handbook says nothing about that.";

    private Library() {
    }

    /** Looks up the two nearest pages, if they are near enough. */
    static ContentRetriever search(EmbeddingModel map, List<Page> pages) {
        var store = new InMemoryEmbeddingStore<TextSegment>();
        var texts = pages.stream().map(p -> TextSegment.from("Page %d, %s: %s".formatted(p.number(), p.title(), p.text()), Metadata.from(Map.of("page", p.number())))).toList();
        store.addAll(map.embedAll(texts).content(), texts);
        return EmbeddingStoreContentRetriever.builder().embeddingStore(store).embeddingModel(map).maxResults(2).minScore(0.6).build();
    }

    /** An assistant that looks up before it answers. The library decides how the pages and the question are put together. */
    static Assistant simple(ChatModel model, ContentRetriever search) {
        return AiServices.builder(Assistant.class).chatModel(model).contentRetriever(search).build();
    }

    /** The same, but with our own order: the pages come first, and the question at the end. */
    static Assistant careful(ChatModel model, ContentRetriever search) {
        var order = DefaultContentInjector.builder().promptTemplate(PromptTemplate.from("Pages of the handbook:\n{{contents}}\n\nQuestion: {{userMessage}}")).build();
        var lookUp = DefaultRetrievalAugmentor.builder().contentRetriever(search).contentInjector(order).build();
        return AiServices.builder(Assistant.class).chatModel(model).retrievalAugmentor(lookUp).build();
    }

    /** Asks only if a page was found. Without one, the library would simply pass the question on. */
    static String answer(Assistant assistant, ContentRetriever search, String question) {
        return search.retrieve(Query.from(question)).isEmpty() ? NOTHING : assistant.ask(question).content().strip();
    }

    static List<Integer> pages(List<Content> sources) {
        return sources.stream().map(c -> c.textSegment().metadata().getInteger("page")).toList();
    }
}
