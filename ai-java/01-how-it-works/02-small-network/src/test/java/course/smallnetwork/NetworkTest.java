package course.smallnetwork;

import static org.junit.jupiter.api.Assertions.assertArrayEquals;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import org.junit.jupiter.api.Test;

/** The network: the calculated slopes are the measured ones, and it learns what one neuron cannot. */
class NetworkTest {

    @Test
    void blameIsTheSlope() {
        var network = new Network(2, 4, 7);
        double[] inputs = {0.7, -1.3};
        for (double truth : new double[] {0, 1}) {
            double[] blame = network.correct(inputs, truth, 0);
            for (int h = 0; h < 4; h++) {
                assertEquals(network.measuredSlope(h, 0, inputs, truth), blame[h] * inputs[0], 1e-7);
                assertEquals(network.measuredSlope(h, 2, inputs, truth), blame[h], 1e-7);
            }
        }
    }

    @Test
    void aStepMakesTheSurpriseSmaller() {
        var network = new Network(2, 3, 1);
        double before = network.surprise(new double[] {1, 0}, 1);
        network.correct(new double[] {1, 0}, 1, 0.1);
        assertTrue(network.surprise(new double[] {1, 0}, 1) < before);
    }

    @Test
    void oneNeuronStaysAtFiftyPercent() {
        assertArrayEquals(new double[] {0, 0, 0}, Demo.oneNeuron(1000), 1e-9);
    }

    @Test
    void theNetworkUnderstandsTheCustomers() {
        assertTrue(Demo.starts(3) > 45);
        assertEquals(0, Demo.starts(1));
    }

    @Test
    void theSameSeedGivesTheSameNetwork() {
        assertEquals(new Network(2, 3, 9).predict(new double[] {1, 1}), new Network(2, 3, 9).predict(new double[] {1, 1}));
    }
}
