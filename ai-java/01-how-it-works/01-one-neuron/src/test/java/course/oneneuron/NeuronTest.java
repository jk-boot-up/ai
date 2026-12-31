package course.oneneuron;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.List;
import org.junit.jupiter.api.Test;

/** One neuron: what it says before learning, how one step changes it, and what it can and cannot learn. */
class NeuronTest {

    @Test
    void knowsNothingAtFirst() {
        assertEquals(0.5, new Neuron(2).predict(new double[] {3, 7}));
    }

    @Test
    void oneStepGoesTowardsTheTruth() {
        for (boolean truth : new boolean[] {true, false}) {
            var neuron = new Neuron(1);
            neuron.correct(new double[] {1}, truth, 0.1);
            assertEquals(truth, neuron.predict(new double[] {1}) > 0.5);
        }
    }

    @Test
    void anInputOfZeroIsNotToBlame() {
        var neuron = new Neuron(2);
        neuron.correct(new double[] {1, 0}, true, 0.5);
        assertEquals(0, neuron.weights()[1]);
    }

    @Test
    void learnsAllTwelveGuests() {
        var neuron = new Neuron(2);
        neuron.learn(Demo.CUSTOMERS, 100, 0.5);
        assertEquals(12, neuron.right(Demo.CUSTOMERS));
        assertTrue(neuron.weights()[0] > 0, "visits speak for coming back");
        assertTrue(neuron.weights()[1] < 0, "a complaint speaks against it");
    }

    @Test
    void cannotLearnWhatContradictsItself() {
        var twins = List.of(new Customer("a", 5, false, true), new Customer("b", 5, false, false));
        var neuron = new Neuron(2);
        neuron.learn(twins, 1000, 0.05);
        assertEquals(0.5, neuron.predict(twins.getFirst().numbers()), 0.02);
    }
}
