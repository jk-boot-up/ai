package course.smallnetwork;

import java.util.Arrays;
import java.util.Locale;
import java.util.stream.Collectors;

/** A shop sends a coupon, a letter, or both. One neuron cannot understand the customers, but a small network can. */
public class Demo {

    static final double[][] SENT = {{0, 0}, {1, 0}, {0, 1}, {1, 1}};
    static final double[] BOUGHT = {0, 1, 1, 0};
    static final String[] NAMES = {"nothing", "a coupon", "a letter", "both"};

    public static void main(String[] args) {
        System.out.println("What the customers did");
        for (int i = 0; i < SENT.length; i++) {
            print("%-9s %s", NAMES[i], BOUGHT[i] == 1 ? "bought something" : "did not buy");
        }

        System.out.println("\nOne neuron tries");
        double[] weights = oneNeuron(5000);
        for (int i = 0; i < SENT.length; i++) {
            print("%-9s %.0f%%", NAMES[i], 100 / (1 + Math.exp(-(weights[0] * SENT[i][0] + weights[1] * SENT[i][1] + weights[2]))));
        }

        System.out.println("\nThree neurons in between");
        var network = new Network(2, 3, 5);
        print("%d adjustable numbers", network.size());
        print("before learning: %s", chances(network));

        System.out.println("\nThe blame goes backwards");
        double measured = network.measuredSlope(0, 1, SENT[2], 1);
        double[] blame = network.correct(SENT[2], 1, 0);
        print("the letter: the truth is yes, the network says %.0f%%", 100 * network.predict(SENT[2]));
        print("blame of the hidden neurons: %s", Arrays.stream(blame).mapToObj(b -> String.format(Locale.ROOT, "%+.3f", b)).collect(Collectors.joining(", ")));
        print("one weight, calculated %+.6f, measured %+.6f", blame[0], measured);

        System.out.println("\nLearning");
        int done = 0;
        for (int rounds : new int[] {100, 1000, 5000}) {
            for (; done < rounds; done++) {
                for (int i = 0; i < SENT.length; i++) {
                    network.correct(SENT[i], BOUGHT[i], 0.5);
                }
            }
            print("after %4d rounds: %s", rounds, chances(network));
        }

        System.out.println("\nWhat the neurons in between look for");
        for (int i = 0; i < SENT.length; i++) {
            print("%-9s %s", NAMES[i], Arrays.stream(network.middle(SENT[i])).mapToObj(v -> v > 0.5 ? "on " : "off").collect(Collectors.joining(" ")));
        }

        System.out.println("\nDoes it always work");
        for (int neurons : new int[] {1, 2, 3, 8}) {
            print("%d in between: learned from %2d of 50 different starts", neurons, starts(neurons));
        }
    }

    /** The same task for a neuron alone: two weights and a bias. */
    static double[] oneNeuron(int rounds) {
        double[] w = new double[3];
        for (int round = 0; round < rounds; round++) {
            double[] step = new double[3];
            for (int i = 0; i < SENT.length; i++) {
                double mistake = 1 / (1 + Math.exp(-(w[0] * SENT[i][0] + w[1] * SENT[i][1] + w[2]))) - BOUGHT[i];
                step[0] += mistake * SENT[i][0];
                step[1] += mistake * SENT[i][1];
                step[2] += mistake;
            }
            Arrays.setAll(w, i -> w[i] - 0.5 * step[i]);
        }
        return w;
    }

    static int starts(int neurons) {
        int good = 0;
        for (int seed = 0; seed < 50; seed++) {
            var network = new Network(2, neurons, seed);
            for (int round = 0; round < 5000; round++) {
                for (int i = 0; i < SENT.length; i++) {
                    network.correct(SENT[i], BOUGHT[i], 0.5);
                }
            }
            boolean all = true;
            for (int i = 0; i < SENT.length; i++) {
                all &= Math.abs(network.predict(SENT[i]) - BOUGHT[i]) < 0.1;
            }
            good += all ? 1 : 0;
        }
        return good;
    }

    private static String chances(Network network) {
        var out = new StringBuilder();
        for (int i = 0; i < SENT.length; i++) {
            out.append(i == 0 ? "" : ", ").append(String.format(Locale.ROOT, "%s %.0f%%", NAMES[i], 100 * network.predict(SENT[i])));
        }
        return out.toString();
    }

    private static void print(String text, Object... values) {
        System.out.println("  " + String.format(Locale.ROOT, text, values));
    }
}
