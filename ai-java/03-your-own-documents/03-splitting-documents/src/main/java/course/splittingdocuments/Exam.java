package course.splittingdocuments;

import course.splittingdocuments.Manual.Question;
import dev.langchain4j.data.embedding.Embedding;
import dev.langchain4j.data.segment.TextSegment;
import dev.langchain4j.model.embedding.EmbeddingModel;
import dev.langchain4j.store.embedding.CosineSimilarity;
import java.util.List;

/** Checks whether the piece that is found also contains the whole answer. */
public class Exam {

    private final EmbeddingModel map;
    private final List<String> pieces;
    private final List<Embedding> places;

    public Exam(EmbeddingModel map, List<String> pieces) {
        this.map = map;
        this.pieces = pieces;
        this.places = map.embedAll(pieces.stream().map(TextSegment::from).toList()).content();
    }

    /** The piece that lies nearest to the question. */
    public String find(String question) {
        Embedding place = map.embed(question).content();
        int best = 0;
        for (int i = 1; i < pieces.size(); i++) {
            if (CosineSimilarity.between(place, places.get(i)) > CosineSimilarity.between(place, places.get(best))) {
                best = i;
            }
        }
        return pieces.get(best);
    }

    static boolean complete(String piece, Question question) {
        return question.needed().stream().allMatch(piece::contains);
    }

    public long right(List<Question> questions) {
        return questions.stream().filter(q -> complete(find(q.text()), q)).count();
    }
}
