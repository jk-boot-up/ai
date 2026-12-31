package course.vectorindex;

import java.util.Arrays;
import java.util.Comparator;
import java.util.List;
import java.util.PriorityQueue;
import java.util.stream.IntStream;

/** Sorts all places into drawers. A search only opens the drawers that lie nearest to the question. */
public class Index {

    /** What was found, best first, and how many comparisons it took. */
    public record Result(List<Integer> found, int compared) {
    }

    private final float[][] places;
    private final float[][] labels;         // the middle of each drawer
    private final int[][] drawers;          // the numbers of the places in it

    /** Finds good drawers by itself: put every place into the nearest drawer, move each label to the middle, and repeat. */
    public Index(float[][] places, int count, int rounds) {
        this.places = places;
        this.labels = IntStream.range(0, count).mapToObj(d -> places[(int) ((long) d * places.length / count)].clone()).toArray(float[][]::new);
        int[] where = new int[places.length];
        for (int round = 0; round < rounds; round++) {
            Arrays.parallelSetAll(where, i -> nearest(places[i]));
            if (round < rounds - 1) {
                moveLabels(where);
            }
        }
        var sizes = new int[count];
        for (int d : where) {
            sizes[d]++;
        }
        drawers = Arrays.stream(sizes).mapToObj(int[]::new).toArray(int[][]::new);
        for (int i = places.length - 1; i >= 0; i--) {
            drawers[where[i]][--sizes[where[i]]] = i;
        }
    }

    private int nearest(float[] place) {
        int best = 0;
        double most = -2;
        for (int d = 0; d < labels.length; d++) {
            double similarity = product(place, labels[d]);
            if (similarity > most) {
                most = similarity;
                best = d;
            }
        }
        return best;
    }

    private void moveLabels(int[] where) {
        var sums = new float[labels.length][labels[0].length];
        for (int i = 0; i < where.length; i++) {
            for (int j = 0; j < sums[0].length; j++) {
                sums[where[i]][j] += places[i][j];
            }
        }
        for (int d = 0; d < sums.length; d++) {
            double length = Math.sqrt(product(sums[d], sums[d]));
            if (length > 0) {                                           // an empty drawer keeps its label
                for (int j = 0; j < sums[d].length; j++) {
                    labels[d][j] = (float) (sums[d][j] / length);
                }
            }
        }
    }

    /** Compares only with the places in the nearest drawers. */
    public Result search(float[] question, int count, int open) {
        int[] all = IntStream.range(0, labels.length).toArray();
        int[] candidates = best(labels, question, all, open).stream().flatMapToInt(d -> Arrays.stream(drawers[d])).toArray();
        return new Result(best(places, question, candidates, count), labels.length + candidates.length);
    }

    /** The slow and certain way: compares with everything. */
    public static Result searchAll(float[][] places, float[] question, int count) {
        return new Result(best(places, question, IntStream.range(0, places.length).toArray(), count), places.length);
    }

    /** Keeps only the best few while it walks through the candidates once. The worst of them is always at the front. */
    private static List<Integer> best(float[][] places, float[] question, int[] candidates, int count) {
        var few = new PriorityQueue<Near>(Comparator.comparingDouble(Near::similarity));
        for (int i : candidates) {
            double similarity = product(question, places[i]);
            if (few.size() < count) {
                few.add(new Near(i, similarity));
            } else if (similarity > few.peek().similarity()) {
                few.poll();
                few.add(new Near(i, similarity));
            }
        }
        return few.stream().sorted(Comparator.comparingDouble(Near::similarity).reversed()).map(Near::number).toList();
    }

    private record Near(int number, double similarity) {
    }

    static double product(float[] a, float[] b) {
        float sum = 0;
        for (int i = 0; i < a.length; i++) {
            sum += a[i] * b[i];
        }
        return sum;
    }

    int[] sizes() {
        return Arrays.stream(drawers).mapToInt(d -> d.length).toArray();
    }
}
