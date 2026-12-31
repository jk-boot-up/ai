package course.nextword;

import java.util.List;
import java.util.Locale;
import java.util.Random;
import java.util.stream.Collectors;
import java.util.stream.IntStream;

/** A cookbook of short sentences teaches a tiny model to write recipes, word by word. */
public class Demo {

    public static void main(String[] args) {
        List<String> all = Recipes.sentences(200, 1);
        List<String> read = all.subList(0, 150), fresh = all.subList(150, 200);

        System.out.println("The cookbook");
        read.stream().limit(3).forEach(Demo::print);
        print("%d sentences to read, and %d that it never gets to see", read.size(), fresh.size());

        System.out.println("\nCounting");
        var one = new NextWord(1);
        one.read(read);
        print("after \"the\":    %s", guesses(one, "the"));
        print("after \"into\":   %s", guesses(one, "into"));
        print("after \"wooden\": %s", guesses(one, "wooden"));

        System.out.println("\nWriting");
        print("always the most likely word: %s", one.write(0, new Random(1)));
        var random = new Random(3);
        for (int i = 0; i < 3; i++) {
            print("with a little chance: %s", one.write(1, random));
        }

        System.out.println("\nLooking further back");
        for (int back : new int[] {1, 2, 4}) {
            var model = new NextWord(back);
            model.read(read);
            print("%d word%s back: %s", back, back == 1 ? " " : "s", model.write(1, new Random(8)));
        }

        System.out.println("\nThe price of a long memory");
        for (int back : new int[] {0, 1, 2, 4, 8}) {
            var model = new NextWord(back);
            model.read(read);
            double[] test = model.test(fresh);
            print("%d back: has an idea in %3.0f%% of the places, first guess right in %2.0f%%, %4d entries", back, 100 * test[0], 100 * test[1], model.size());
        }

        System.out.println("\nWarm and cold");
        for (double warmth : new double[] {0.2, 1, 5}) {
            var choices = one.next(List.of("cut", "the"));
            var dice = new Random(1);
            long top = IntStream.range(0, 1000).filter(i -> NextWord.choose(choices, warmth, dice).equals(choices.getFirst().getKey())).count();
            print("warmth %.1f: takes the favourite \"%s\" in %3d of 1000 cases", warmth, choices.getFirst().getKey(), top);
        }
    }

    private static String guesses(NextWord model, String word) {
        return model.next(List.of(word)).stream().limit(4)
                .map(e -> String.format(Locale.ROOT, "%s %.0f%%", e.getKey(), 100 * e.getValue()))
                .collect(Collectors.joining(", "));
    }

    private static void print(String text, Object... values) {
        System.out.println("  " + (values.length == 0 ? text : String.format(Locale.ROOT, text, values)));
    }
}
