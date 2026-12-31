package course.attention;

import java.util.Arrays;
import java.util.List;
import java.util.Locale;
import java.util.Random;
import java.util.stream.Collectors;

/** What does "it" mean? The word finds out by itself, by looking at the other words. */
public class Demo {

    // Set by hand, so that they can be read. A real model learns thousands of such numbers for each word.
    // The label says: is it a thing, can it be too large, does it hold other things.
    static final double[] LAMP = {4, 3, 0}, BOX = {4, 0, 3}, SMALL_WORD = {0, 0, 0};
    static final List<String> SENTENCE = List.of("the", "lamp", "does", "not", "fit", "into", "the", "box", "because", "it", "is", "too");

    public static void main(String[] args) {
        System.out.println("The riddle");
        print("%s large: what is too large?", String.join(" ", SENTENCE));
        print("%s small: what is too small?", String.join(" ", SENTENCE));

        System.out.println("\nQuestion and label");
        double[] large = {2, 2, 0}, small = {2, 0, 2};
        print("it asks for a thing that can be too large: %s", numbers(large));
        print("label of lamp: %s, fits with %.0f", numbers(LAMP), Attention.dot(large, LAMP));
        print("label of box:  %s, fits with %.0f", numbers(BOX), Attention.dot(large, BOX));
        print("label of the:  %s, fits with %.0f", numbers(SMALL_WORD), Attention.dot(large, SMALL_WORD));

        System.out.println("\nWhere it looks");
        print("too large: %s", strongest(look(large)));
        print("too small: %s", strongest(look(small)));

        System.out.println("\nWhat it knows afterwards");
        double[][] contents = labels();
        print("before: %s", numbers(contents[9]));
        print("after:  %s, almost the lamp", numbers(Attention.mix(new double[][] {look(large)}, contents)[0]));

        System.out.println("\nNo looking ahead");
        double[][] equal = new double[4][3];
        for (double[] row : Attention.looks(equal, equal, true)) {
            print("%s", Arrays.stream(row).mapToObj(v -> String.format(Locale.ROOT, "%3.0f%%", 100 * v)).collect(Collectors.joining(" ")));
        }

        System.out.println("\nThe price");
        for (int words : new int[] {10, 100, 1000}) {
            var random = new Random(1);
            double[][] q = new double[words][8];
            Arrays.stream(q).forEach(r -> Arrays.setAll(r, i -> random.nextGaussian()));
            double[][] looks = Attention.looks(q, q, false);
            print("%4d words: %,9d looks", words, (long) looks.length * looks[0].length);
        }
    }

    static double[][] labels() {
        return SENTENCE.stream().map(w -> w.equals("lamp") ? LAMP : w.equals("box") ? BOX : SMALL_WORD).toArray(double[][]::new);
    }

    /** Where the word "it" looks, if it asks this question. */
    static double[] look(double[] question) {
        double[][] questions = new double[SENTENCE.size()][3];
        questions[SENTENCE.indexOf("it")] = question;
        return Attention.looks(questions, labels(), false)[SENTENCE.indexOf("it")];
    }

    private static String strongest(double[] look) {
        double lamp = look[1], box = look[7];
        return String.format(Locale.ROOT, "lamp %.0f%%, box %.0f%%, all the others together %.0f%%", 100 * lamp, 100 * box, 100 * (1 - lamp - box));
    }

    private static String numbers(double[] v) {
        return Arrays.stream(v).mapToObj(x -> String.format(Locale.ROOT, "%.1f", x)).collect(Collectors.joining(" "));
    }

    private static void print(String text, Object... values) {
        System.out.println("  " + String.format(Locale.ROOT, text, values));
    }
}
