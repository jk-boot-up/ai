package course.vectorindex;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.Arrays;
import java.util.List;
import org.junit.jupiter.api.Test;

/** The drawers, with few enough places to check everything. */
class IndexTest {

    private final float[][] places = Photos.make(2_000, 20, 5);
    private final Index index = new Index(places, 20, 4);

    @Test
    void everyPlaceIsInExactlyOneDrawer() {
        assertEquals(places.length, Arrays.stream(index.sizes()).sum());
    }

    @Test
    void withAllDrawersOpenItIsExact() {
        for (int q = 0; q < 50; q++) {
            assertEquals(Index.searchAll(places, places[q], 5).found(), index.search(places[q], 5, 20).found());
        }
    }

    @Test
    void findsItselfFirst() {
        assertEquals(7, index.search(places[7], 3, 1).found().getFirst());
    }

    @Test
    void opensOnlyAFewDrawers() {
        assertTrue(index.search(places[7], 3, 1).compared() < places.length / 2);
    }

    @Test
    void theBestComesFirst() {
        float[][] three = {{1, 0}, {0, 1}, {0.8f, 0.6f}};
        assertEquals(List.of(0, 2), Index.searchAll(three, new float[] {1, 0}, 2).found());
    }
}
