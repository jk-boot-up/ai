package course.betterretrieval;

import java.util.List;
import java.util.Map;

/** Finds pages for a question. The numbers of the best pages come first. */
@FunctionalInterface
public interface Finder {

    List<Integer> find(String question, int count);

    /** For how many questions the right page is among the first ones. */
    default int right(Map<String, String> questions, int first) {
        return (int) questions.entrySet().stream().filter(q -> find(q.getKey(), first).stream().anyMatch(page -> Shelf.name(page).equals(q.getValue()))).count();
    }
}
