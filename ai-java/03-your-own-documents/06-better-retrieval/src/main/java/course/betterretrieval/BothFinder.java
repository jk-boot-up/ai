package course.betterretrieval;

import java.util.Comparator;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/** Joins two searches. Only the rank counts, because their numbers cannot be compared. */
public class BothFinder implements Finder {

    private static final int DEEP = 6, CALM = 10;

    private final List<Finder> finders;

    public BothFinder(Finder... finders) {
        this.finders = List.of(finders);
    }

    @Override
    public List<Integer> find(String question, int count) {
        var points = new HashMap<Integer, Double>();
        for (Finder finder : finders) {
            List<Integer> found = finder.find(question, DEEP);
            for (int rank = 0; rank < found.size(); rank++) {
                points.merge(found.get(rank), 1.0 / (CALM + rank), Double::sum);
            }
        }
        return points.entrySet().stream().sorted(Map.Entry.<Integer, Double>comparingByValue(Comparator.reverseOrder()).thenComparing(Map.Entry.comparingByKey()))
                .limit(count).map(Map.Entry::getKey).toList();
    }
}
