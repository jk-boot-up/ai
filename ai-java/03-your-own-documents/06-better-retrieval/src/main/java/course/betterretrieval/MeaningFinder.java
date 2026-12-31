package course.betterretrieval;

import dev.langchain4j.data.embedding.Embedding;
import dev.langchain4j.data.segment.TextSegment;
import dev.langchain4j.model.embedding.EmbeddingModel;
import dev.langchain4j.store.embedding.CosineSimilarity;
import java.util.Comparator;
import java.util.List;
import java.util.stream.IntStream;

/** Searches by meaning, on the map that a small model draws. */
public class MeaningFinder implements Finder {

    private final EmbeddingModel map;
    private final List<Embedding> places;

    public MeaningFinder(EmbeddingModel map, List<String> pages) {
        this.map = map;
        this.places = map.embedAll(pages.stream().map(TextSegment::from).toList()).content();
    }

    @Override
    public List<Integer> find(String question, int count) {
        Embedding place = map.embed(question).content();
        return IntStream.range(0, places.size()).boxed()
                .sorted(Comparator.comparingDouble((Integer i) -> -CosineSimilarity.between(place, places.get(i)))).limit(count).toList();
    }
}
