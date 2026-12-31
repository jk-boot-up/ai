package course.vectorindex;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.io.IOException;
import java.nio.file.Path;
import java.util.Arrays;
import java.util.List;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

/** The index of Lucene, with few enough photos to check everything. */
class PhotoIndexTest {

    private final float[][] places = Photos.make(1_000, 10, 5);

    private PhotoIndex index(Path folder) throws IOException {
        var countries = new String[places.length];
        Arrays.setAll(countries, i -> i % 100 == 0 ? "Iceland" : "Italy");
        PhotoIndex.write(folder, places, countries);
        return PhotoIndex.open(folder);
    }

    @Test
    void findsItselfFirst(@TempDir Path folder) throws IOException {
        try (var index = index(folder)) {
            assertEquals(7, index.search(places[7], 5, 20).getFirst());
        }
    }

    @Test
    void withMuchEffortItIsAsGoodAsTheExactWay(@TempDir Path folder) throws IOException {
        try (var index = index(folder)) {
            int found = 0;
            for (int q = 0; q < 20; q++) {
                found += Demo.common(index.search(places[q], 10, 200), Demo.exact(places, places[q], 10));
            }
            assertTrue(found >= 196, "found " + found + " of 200");
        }
    }

    @Test
    void aRareCountryIsStillFound(@TempDir Path folder) throws IOException {
        try (var index = index(folder)) {
            List<Integer> iceland = index.search(places[7], 10, 20, "Iceland");
            assertEquals(10, iceland.size());
            assertTrue(iceland.stream().allMatch(i -> i % 100 == 0));
        }
    }
}
