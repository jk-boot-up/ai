package course.embeddingsearch;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import course.tape.Tape;
import java.io.IOException;
import java.util.List;
import org.junit.jupiter.api.Test;

/** The mathematics by itself, and the search with the recorded places of the real model. */
class SearchTest {

    @Test
    void onlyTheDirectionCounts() {
        assertEquals(1, Meaning.similarity(new float[] {1, 2}, new float[] {10, 20}), 1e-9);
        assertEquals(0, Meaning.similarity(new float[] {1, 0}, new float[] {0, 5}), 1e-9);
        assertEquals(-1, Meaning.similarity(new float[] {1, 1}, new float[] {-2, -2}), 1e-9);
    }

    @Test
    void wordsOnlyFindThemselves() {
        assertEquals("Grilled trout", Search.byWords(Recipes.ALL, "whole FISH").getFirst().name());
        assertEquals(List.of(), Search.byWords(Recipes.ALL, "seafood"));
    }

    @Test
    void meaningFindsOtherWords() throws Exception {
        try (var tape = Tape.open(); var meaning = new Meaning(tape.url())) {
            var hits = new Search(meaning, Recipes.ALL).byMeaning("seafood", 3);
            assertEquals("Grilled trout", hits.getFirst().recipe().name());
            assertEquals(3, hits.size());
            assertTrue(hits.get(0).similarity() >= hits.get(1).similarity() && hits.get(1).similarity() >= hits.get(2).similarity());
        }
    }

    @Test
    void anErrorIsAnException() {
        try (var tape = Tape.open(); var meaning = new Meaning(tape.url())) {
            assertThrows(IOException.class, () -> meaning.of(List.of("this was never recorded")));
        }
    }
}
