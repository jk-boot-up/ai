package course.savingcalls;

import dev.langchain4j.data.embedding.Embedding;
import dev.langchain4j.model.embedding.EmbeddingModel;
import dev.langchain4j.store.embedding.CosineSimilarity;
import java.util.ArrayList;
import java.util.List;

/** Also recognises questions that mean nearly the same. How near is near enough is a dangerous choice. */
public class SimilarQuestion implements Answers {

    /** A question that was answered before, with its place on the map of meanings. */
    record Known(String question, Embedding place, String answer) {
    }

    /** The nearest known question, and how near it is. */
    record Near(Known known, double similarity) {
    }

    private final Answers behind;
    private final EmbeddingModel map;
    private final double enough;
    private final List<Known> all = new ArrayList<>();
    private int saved;

    public SimilarQuestion(Answers behind, EmbeddingModel map, double enough) {
        this.behind = behind;
        this.map = map;
        this.enough = enough;
    }

    @Override
    public String to(String question) {
        Embedding place = map.embed(question).content();
        Near near = nearest(place);
        if (near != null && near.similarity() >= enough) {
            saved++;
            return near.known().answer();
        }
        String answer = behind.to(question);
        all.add(new Known(question, place, answer));
        return answer;
    }

    Near nearest(Embedding place) {
        Near best = null;
        for (Known k : all) {
            double similarity = CosineSimilarity.between(place, k.place());
            if (best == null || similarity > best.similarity()) {
                best = new Near(k, similarity);
            }
        }
        return best;
    }

    public int saved() {
        return saved;
    }
}
