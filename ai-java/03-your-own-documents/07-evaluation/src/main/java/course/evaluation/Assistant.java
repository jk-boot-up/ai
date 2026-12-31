package course.evaluation;

import course.evaluation.Handbook.Page;
import dev.langchain4j.data.embedding.Embedding;
import dev.langchain4j.data.message.SystemMessage;
import dev.langchain4j.data.message.UserMessage;
import dev.langchain4j.data.segment.TextSegment;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.embedding.EmbeddingModel;
import dev.langchain4j.store.embedding.CosineSimilarity;
import java.util.Comparator;
import java.util.List;
import java.util.stream.Collectors;
import java.util.stream.IntStream;

/** The assistant with the staff handbook, in an old and a new version. Only the place of the pages is different. */
public class Assistant {

    private static final String RULES = """
            You answer questions of the staff. Use only the pages of the handbook, and answer in one short sentence.
            If the answer is not on these pages, write exactly: The handbook says nothing about that.""";

    private final EmbeddingModel map;
    private final ChatModel model;
    private final List<String> pages;
    private final List<Embedding> places;

    public Assistant(EmbeddingModel map, ChatModel model, List<Page> handbook) {
        this.map = map;
        this.model = model;
        this.pages = handbook.stream().map(p -> "Page %d, %s: %s".formatted(p.number(), p.title(), p.text())).toList();
        this.places = map.embedAll(pages.stream().map(TextSegment::from).toList()).content();
    }

    private String lookUp(String question) {
        Embedding place = map.embed(question).content();
        return IntStream.range(0, pages.size()).boxed().sorted(Comparator.comparingDouble((Integer i) -> -CosineSimilarity.between(place, places.get(i))))
                .limit(2).map(pages::get).collect(Collectors.joining("\n"));
    }

    /** The old version: the question, and the pages behind it. */
    public String old(String question) {
        return model.chat(SystemMessage.from(RULES), UserMessage.from(question + "\n\nPages of the handbook:\n" + lookUp(question))).aiMessage().text().strip();
    }

    /** The new version: the pages next to the rules, and the question alone. */
    public String fresh(String question) {
        return model.chat(SystemMessage.from(RULES + "\n\n" + lookUp(question)), UserMessage.from(question)).aiMessage().text().strip();
    }
}
