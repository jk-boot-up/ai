package course.smallnetwork;

import java.util.Arrays;
import java.util.Random;

/** A network with one hidden layer: some neurons look at the inputs, and one neuron looks at them. */
public class Network {

    private final double[][] hidden;      // for each hidden neuron: its weights, and its bias at the end
    private final double[] output;        // the same for the last neuron

    public Network(int inputs, int hiddenNeurons, long seed) {
        var random = new Random(seed);    // different starting values, or all neurons would learn the same
        hidden = new double[hiddenNeurons][inputs + 1];
        output = new double[hiddenNeurons + 1];
        for (double[] neuron : hidden) {
            Arrays.setAll(neuron, i -> random.nextGaussian());
        }
        Arrays.setAll(output, i -> random.nextGaussian());
    }

    private static double squash(double x) {
        return 1 / (1 + Math.exp(-x));
    }

    private static double weigh(double[] neuron, double[] inputs) {
        double sum = neuron[inputs.length];
        for (int i = 0; i < inputs.length; i++) {
            sum += neuron[i] * inputs[i];
        }
        return squash(sum);
    }

    /** What the hidden neurons say. */
    public double[] middle(double[] inputs) {
        double[] said = new double[hidden.length];
        Arrays.setAll(said, h -> weigh(hidden[h], inputs));
        return said;
    }

    /** The chance of a yes. */
    public double predict(double[] inputs) {
        return weigh(output, middle(inputs));
    }

    /** Forwards for the answer, then backwards for the blame. Returns the blame of each hidden neuron. */
    public double[] correct(double[] inputs, double truth, double rate) {
        double[] said = middle(inputs);
        double mistake = weigh(output, said) - truth;
        double[] blame = new double[hidden.length];
        for (int h = 0; h < hidden.length; h++) {
            blame[h] = mistake * output[h] * said[h] * (1 - said[h]);     // through its weight, and through its curve
        }
        for (int h = 0; h < hidden.length; h++) {
            output[h] -= rate * mistake * said[h];
            for (int i = 0; i < inputs.length; i++) {
                hidden[h][i] -= rate * blame[h] * inputs[i];
            }
            hidden[h][inputs.length] -= rate * blame[h];
        }
        output[hidden.length] -= rate * mistake;
        return blame;
    }

    /** How surprised the network is by the truth. */
    public double surprise(double[] inputs, double truth) {
        double p = predict(inputs);
        return -Math.log(truth == 1 ? p : 1 - p);
    }

    /** The slope of the surprise for one hidden weight, measured by moving it a tiny bit both ways. */
    public double measuredSlope(int neuron, int weight, double[] inputs, double truth) {
        double before = hidden[neuron][weight], tiny = 1e-5;
        hidden[neuron][weight] = before + tiny;
        double up = surprise(inputs, truth);
        hidden[neuron][weight] = before - tiny;
        double down = surprise(inputs, truth);
        hidden[neuron][weight] = before;
        return (up - down) / (2 * tiny);
    }

    public int size() {
        return hidden.length * hidden[0].length + output.length;
    }
}
