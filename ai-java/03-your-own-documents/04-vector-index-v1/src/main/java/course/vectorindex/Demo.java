package course.vectorindex;

import java.util.Arrays;
import java.util.Random;

/** A hundred thousand holiday photos, and somebody wants to see similar ones at once. */
public class Demo {

    static final int COUNT = 100_000, QUESTIONS = 100;

    public static void main(String[] args) {
        float[][] photos = Photos.make(COUNT, 300, 1);
        var random = new Random(2);
        var questions = new float[QUESTIONS][];
        Arrays.setAll(questions, q -> Photos.near(photos[random.nextInt(COUNT)], 0.10f, random));

        System.out.println("Looking at everything");
        var exact = new Index.Result[QUESTIONS];
        Arrays.setAll(exact, q -> Index.searchAll(photos, questions[q], 10));
        print("%d photos, %d comparisons for one question", COUNT, exact[0].compared());

        System.out.println("\nDrawers");
        var index = new Index(photos, 300, 6);
        var sizes = Arrays.stream(index.sizes()).summaryStatistics();
        print("%d drawers, with %.0f photos on average, the fullest with %d", sizes.getCount(), sizes.getAverage(), sizes.getMax());

        System.out.println("\nOpening only some");
        for (int open : new int[] {1, 2, 4, 8, 16, 300}) {
            int hits = 0, compared = 0;
            for (int q = 0; q < QUESTIONS; q++) {
                var result = index.search(questions[q], 10, open);
                compared += result.compared();
                hits += (int) result.found().stream().filter(exact[q].found()::contains).count();
            }
            print("%3d open: %6d comparisons, %5.1f percent of the best ten found", open, compared / QUESTIONS, 100.0 * hits / (10 * QUESTIONS));
        }

        System.out.println("\nHow many drawers?");
        for (int drawers : new int[] {30, 300, 1000}) {
            var other = drawers == 300 ? index : new Index(photos, drawers, 4);
            int compared = 0;
            for (float[] question : questions) {
                compared += other.search(question, 10, 1).compared();
            }
            print("%4d drawers, one open: %5d comparisons", drawers, compared / QUESTIONS);
        }
    }

    private static void print(String text, Object... values) {
        System.out.println("  " + text.formatted(values));
    }
}
