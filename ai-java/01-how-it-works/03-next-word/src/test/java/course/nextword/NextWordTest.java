package course.nextword;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Random;
import org.junit.jupiter.api.Test;

/** The tiny language model: counting, choosing, writing and testing. */
class NextWordTest {

    private static NextWord model(int back, String... sentences) {
        var model = new NextWord(back);
        model.read(List.of(sentences));
        return model;
    }

    @Test
    void countsWhatFollows() {
        var model = model(1, "a b", "a b", "a c");
        assertEquals(List.of("b", "c"), model.next(List.of("a")).stream().map(Map.Entry::getKey).toList());
        assertEquals(2 / 3.0, model.next(List.of("a")).getFirst().getValue(), 1e-9);
    }

    @Test
    void hasNoIdeaAboutNewWords() {
        assertTrue(model(1, "a b").next(List.of("z")).isEmpty());
    }

    @Test
    void repeatsTheOnlySentenceItKnows() {
        assertEquals("cut the bread", model(1, "cut the bread").write(0, new Random(1)));
    }

    @Test
    void coldMeansAlwaysTheFavourite() {
        var choices = List.of(Map.entry("x", 0.6), Map.entry("y", 0.4));
        var random = new Random(1);
        for (int i = 0; i < 100; i++) {
            assertEquals("x", NextWord.choose(choices, 0, random));
        }
    }

    @Test
    void aLongMemoryKnowsLessOfNewSentences() {
        List<String> all = Recipes.sentences(200, 1);
        var shortOne = new NextWord(1);
        var longOne = new NextWord(8);
        shortOne.read(all.subList(0, 150));
        longOne.read(all.subList(0, 150));
        assertTrue(longOne.test(all.subList(150, 200))[0] < shortOne.test(all.subList(150, 200))[0]);
        assertEquals(1, longOne.test(all.subList(0, 150))[0]);
    }

    @Test
    void theCookbookHasNoDoubles() {
        List<String> all = Recipes.sentences(200, 3);
        assertEquals(200, new HashSet<>(all).size());
        assertThrows(IllegalArgumentException.class, () -> Recipes.sentences(300, 3));
    }
}
