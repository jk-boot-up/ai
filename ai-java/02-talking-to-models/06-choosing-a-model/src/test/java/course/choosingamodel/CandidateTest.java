package course.choosingamodel;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import course.choosingamodel.Candidate.Choice;
import course.tape.Tape;
import dev.langchain4j.model.ollama.OllamaEmbeddingModel;
import org.junit.jupiter.api.Test;

/** The candidates, and how two of them work together. */
class CandidateTest {

    @Test
    void theWordListOnlyKnowsItsWords() {
        var words = new WordList();
        assertEquals("damage", words.sort("It is BROKEN").department());
        assertEquals("question", words.sort("The book is a sponge").department(), "no word fits");
    }

    @Test
    void theLargeOneIsOnlyAskedInDoubt() {
        Candidate small = letter -> new Choice("bill", letter.length() / 10.0);
        var both = new SmallFirst(small, letter -> new Choice("damage", 1), 0.5);
        assertEquals("bill", both.sort("a long letter").department());
        assertEquals("damage", both.sort("hm").department());
        assertEquals(1, both.passedOn());
    }

    @Test
    void theNearestExampleWins() {
        try (var tape = Tape.open()) {
            var map = OllamaEmbeddingModel.builder().baseUrl(tape.url()).modelName("all-minilm").build();
            var choice = new NearestExample(map, Letters.EXAMPLES).sort(Letters.TEST.get(1).text());
            assertEquals("damage", choice.department());
            assertTrue(choice.sure() > 0.2);
        }
    }

    @Test
    void theExamIsNotKnownBefore() {
        var known = Letters.EXAMPLES.stream().map(Letters.Letter::text).toList();
        assertTrue(Letters.TEST.stream().noneMatch(l -> known.contains(l.text())));
    }
}
