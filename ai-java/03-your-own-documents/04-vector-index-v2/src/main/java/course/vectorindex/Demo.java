package course.vectorindex;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;
import java.util.Comparator;
import java.util.List;
import java.util.Random;
import java.util.logging.Level;
import java.util.logging.Logger;
import java.util.stream.IntStream;

/** The holiday photos again, in the index of a search engine that comes as a library. */
public class Demo {

    /** Lucene reports here that it could be a little faster with an experimental part of Java. We do not need that. */
    private static final Logger QUIET = Logger.getLogger("org.apache.lucene.internal.vectorization.VectorizationProvider");

    static final int COUNT = 10_000, QUESTIONS = 100;
    static final List<String> COUNTRIES = List.of("Italy", "Norway", "Japan", "Peru");

    public static void main(String[] args) throws IOException {
        QUIET.setLevel(Level.OFF);
        float[][] photos = Photos.make(COUNT, 100, 1);
        var random = new Random(2);
        var countries = new String[COUNT];
        Arrays.setAll(countries, i -> COUNTRIES.get(random.nextInt(4)));
        var questions = new float[QUESTIONS][];
        Arrays.setAll(questions, q -> Photos.near(photos[random.nextInt(COUNT)], 0.10f, random));

        Path folder = Files.createTempDirectory("photos");
        try {
            System.out.println("Writing the index");
            PhotoIndex.write(folder, photos, countries);
            print("%d photos are in the index", COUNT);

            try (var index = PhotoIndex.open(folder)) {
                System.out.println("\nHow much effort?");
                for (int effort : new int[] {10, 20, 50, 100}) {
                    int hits = 0;
                    for (float[] question : questions) {
                        hits += common(index.search(question, 10, effort), exact(photos, question, 10));
                    }
                    print("effort %3d: %5.1f percent of the best ten found", effort, 100.0 * hits / (10 * QUESTIONS));
                }

                System.out.println("\nOnly photos from Japan");
                var some = index.search(questions[0], 10, 50);
                print("filtered afterwards: %d of 10 photos are left", some.stream().filter(i -> countries[i].equals("Japan")).count());
                var japan = index.search(questions[0], 10, 50, "Japan");
                print("filtered while searching: %d photos, all from Japan: %s", japan.size(), japan.stream().allMatch(i -> countries[i].equals("Japan")));
            }
        } finally {
            try (var files = Files.walk(folder)) {
                for (Path p : files.sorted(Comparator.reverseOrder()).toList()) {
                    Files.delete(p);
                }
            }
        }
    }

    static List<Integer> exact(float[][] places, float[] question, int count) {
        double[] near = Arrays.stream(places).mapToDouble(p -> IntStream.range(0, p.length).mapToDouble(j -> p[j] * question[j]).sum()).toArray();
        return IntStream.range(0, places.length).boxed().sorted(Comparator.comparingDouble((Integer i) -> -near[i])).limit(count).toList();
    }

    static int common(List<Integer> a, List<Integer> b) {
        return (int) a.stream().filter(b::contains).count();
    }

    private static void print(String text, Object... values) {
        System.out.println("  " + text.formatted(values));
    }
}
