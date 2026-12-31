package course.choosingamodel;

import dev.langchain4j.data.embedding.Embedding;
import dev.langchain4j.model.embedding.EmbeddingModel;
import dev.langchain4j.store.embedding.CosineSimilarity;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/** A tiny model puts texts on a map of meanings. The nearest solved example decides. */
public class NearestExample implements Candidate {

    private final EmbeddingModel map;
    private final Map<Letters.Letter, Embedding> places = new HashMap<>();

    public NearestExample(EmbeddingModel map, List<Letters.Letter> examples) {
        this.map = map;
        examples.forEach(e -> places.put(e, map.embed(e.text()).content()));
    }

    /** It is sure if the best department is clearly nearer than the next one. */
    @Override
    public Choice sort(String letter) {
        Embedding place = map.embed(letter).content();
        var best = new HashMap<String, Double>();
        places.forEach((example, there) -> best.merge(example.department(), CosineSimilarity.between(place, there), Math::max));
        var order = best.entrySet().stream().sorted(Map.Entry.<String, Double>comparingByValue().reversed()).toList();
        return new Choice(order.get(0).getKey(), order.get(0).getValue() - order.get(1).getValue());
    }
}
