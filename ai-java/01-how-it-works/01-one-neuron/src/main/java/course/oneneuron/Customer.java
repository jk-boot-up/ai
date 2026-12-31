package course.oneneuron;

/** What the café knows about a guest, and whether the guest came back. */
public record Customer(String name, int visits, boolean complained, boolean cameBack) {

    /** The same as numbers, because a neuron understands nothing else. Visits are divided by ten, so that all numbers have a similar size. */
    public double[] numbers() {
        return new double[] {visits / 10.0, complained ? 1 : 0};
    }
}
