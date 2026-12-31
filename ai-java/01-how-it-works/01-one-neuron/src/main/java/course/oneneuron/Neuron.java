package course.oneneuron;

import java.util.List;

/** One neuron: it weighs its inputs, adds them up, and says how likely a yes is. */
public class Neuron {

    private final double[] weights;
    private double bias;

    public Neuron(int inputs) {
        weights = new double[inputs];
    }

    /** The chance of a yes, between 0 and 1. */
    public double predict(double[] inputs) {
        double sum = bias;
        for (int i = 0; i < weights.length; i++) {
            sum += weights[i] * inputs[i];
        }
        return 1 / (1 + Math.exp(-sum));
    }

    /** One small step: every weight moves a little against the mistake, in proportion to its input. */
    public void correct(double[] inputs, boolean truth, double rate) {
        double mistake = predict(inputs) - (truth ? 1 : 0);
        for (int i = 0; i < weights.length; i++) {
            weights[i] -= rate * mistake * inputs[i];
        }
        bias -= rate * mistake;
    }

    /** Goes through all customers again and again. */
    public void learn(List<Customer> customers, int rounds, double rate) {
        for (int round = 0; round < rounds; round++) {
            for (Customer c : customers) {
                correct(c.numbers(), c.cameBack(), rate);
            }
        }
    }

    /** How surprised the neuron is by the truth, on average. 0 would be perfect, and 0.69 is a coin. */
    public double surprise(List<Customer> customers) {
        return customers.stream()
                .mapToDouble(c -> -Math.log(c.cameBack() ? predict(c.numbers()) : 1 - predict(c.numbers())))
                .average()
                .orElseThrow();
    }

    public long right(List<Customer> customers) {
        return customers.stream().filter(c -> predict(c.numbers()) >= 0.5 == c.cameBack()).count();
    }

    public double[] weights() {
        return weights.clone();
    }

    public double bias() {
        return bias;
    }
}
