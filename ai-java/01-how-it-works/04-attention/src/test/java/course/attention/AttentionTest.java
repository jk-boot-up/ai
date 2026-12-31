package course.attention;

import static org.junit.jupiter.api.Assertions.assertArrayEquals;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.Arrays;
import org.junit.jupiter.api.Test;

/** Attention: shares that add up, no looking ahead, and the right meaning of "it". */
class AttentionTest {

    @Test
    void sharesAddUpToOneEvenForHugeScores() {
        assertEquals(1, Arrays.stream(Attention.shares(new double[] {1000, 999, -1000})).sum(), 1e-9);
        assertArrayEquals(new double[] {0.5, 0.5}, Attention.shares(new double[] {3, 3}), 1e-9);
    }

    @Test
    void nobodyLooksAhead() {
        double[][] q = {{1, 0}, {0, 1}, {1, 1}};
        double[][] looks = Attention.looks(q, q, true);
        assertEquals(0, looks[0][1]);
        assertEquals(0, looks[1][2]);
        assertEquals(1, looks[0][0]);
    }

    @Test
    void theQuestionDecidesWhatItMeans() {
        assertTrue(Demo.look(new double[] {2, 2, 0})[1] > 0.9, "too large: the lamp");
        assertTrue(Demo.look(new double[] {2, 0, 2})[7] > 0.9, "too small: the box");
    }

    @Test
    void mixingTakesContentsInProportion() {
        double[][] mixed = Attention.mix(new double[][] {{0.25, 0.75}}, new double[][] {{4, 0}, {0, 4}});
        assertArrayEquals(new double[] {1, 3}, mixed[0], 1e-9);
    }
}
