package course.attention;

import java.util.Arrays;

/** Attention: every word asks a question, every word shows a label, and good matches pass on what they know. */
public final class Attention {

    private Attention() {
    }

    /** How well two lists of numbers fit together. */
    static double dot(double[] a, double[] b) {
        double sum = 0;
        for (int i = 0; i < a.length; i++) {
            sum += a[i] * b[i];
        }
        return sum;
    }

    /** Turns any scores into shares that add up to one. */
    public static double[] shares(double[] scores) {
        double highest = Arrays.stream(scores).max().orElseThrow();     // keeps the numbers small, and changes no share
        double[] grown = Arrays.stream(scores).map(s -> Math.exp(s - highest)).toArray();
        double sum = Arrays.stream(grown).sum();
        return Arrays.stream(grown).map(g -> g / sum).toArray();
    }

    /** For every word: how much it looks at each word. With onlyBack, no word sees the ones that come after it. */
    public static double[][] looks(double[][] questions, double[][] labels, boolean onlyBack) {
        int n = questions.length;
        double calm = Math.sqrt(labels[0].length);                      // long lists would give huge scores
        double[][] looks = new double[n][n];
        for (int i = 0; i < n; i++) {
            double[] scores = new double[n];
            for (int j = 0; j < n; j++) {
                scores[j] = onlyBack && j > i ? Double.NEGATIVE_INFINITY : dot(questions[i], labels[j]) / calm;
            }
            looks[i] = shares(scores);
        }
        return looks;
    }

    /** What each word knows afterwards: a mixture of all contents, in proportion to how much it looked at them. */
    public static double[][] mix(double[][] looks, double[][] contents) {
        double[][] out = new double[looks.length][contents[0].length];
        for (int i = 0; i < looks.length; i++) {
            for (int j = 0; j < contents.length; j++) {
                for (int k = 0; k < contents[j].length; k++) {
                    out[i][k] += looks[i][j] * contents[j][k];
                }
            }
        }
        return out;
    }
}
