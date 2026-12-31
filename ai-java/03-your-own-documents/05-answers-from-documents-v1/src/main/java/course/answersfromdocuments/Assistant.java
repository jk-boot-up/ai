package course.answersfromdocuments;

import course.answersfromdocuments.Handbook.Page;
import java.io.IOException;
import java.util.Comparator;
import java.util.List;
import java.util.stream.Collectors;
import java.util.stream.IntStream;

/** Looks up the right pages first, and only then lets the model write an answer. */
public class Assistant {

    /** The answer, and the pages that the model was given. */
    public record Answer(String text, List<Page> pages) {
    }

    /** A page, and how near it is to the question. */
    record Near(Page page, double similarity) {
    }

    static final String NOTHING = "The handbook says nothing about that.";

    private static final String RULES = """
            You answer questions of the staff. Use only the pages below, and answer in one short sentence.
            If the answer is not on these pages, write exactly: The handbook says nothing about that.

            """;

    private final Ollama models;
    private final List<Page> pages;
    private final float[][] places;
    private final double enough;

    public Assistant(Ollama models, List<Page> pages, double enough) throws IOException, InterruptedException {
        this.models = models;
        this.pages = pages;
        this.enough = enough;
        this.places = models.places(pages.stream().map(p -> p.title() + ": " + p.text()).toList());
    }

    /** The pages that lie nearest to the question. */
    List<Near> lookUp(String question, int count) throws IOException, InterruptedException {
        float[] place = models.places(List.of(question))[0];
        return IntStream.range(0, places.length).mapToObj(i -> new Near(pages.get(i), product(place, places[i])))
                .sorted(Comparator.comparingDouble(Near::similarity).reversed()).limit(count).toList();
    }

    public Answer ask(String question) throws IOException, InterruptedException {
        List<Page> found = lookUp(question, 2).stream().filter(n -> n.similarity() >= enough).map(Near::page).toList();
        if (found.isEmpty()) {
            return new Answer(NOTHING, List.of());                     // the model is not even asked
        }
        return new Answer(models.write(prompt(found), question), found);
    }

    static String prompt(List<Page> found) {
        return RULES + found.stream().map(p -> "Page %d, %s: %s".formatted(p.number(), p.title(), p.text())).collect(Collectors.joining("\n"));
    }

    /** These places all have length one, so the product is the similarity. */
    private static double product(float[] a, float[] b) {
        double sum = 0;
        for (int i = 0; i < a.length; i++) {
            sum += a[i] * b[i];
        }
        return sum;
    }
}
