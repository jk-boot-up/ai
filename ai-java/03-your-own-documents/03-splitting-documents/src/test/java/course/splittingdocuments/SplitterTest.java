package course.splittingdocuments;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.List;
import org.junit.jupiter.api.Test;

/** All three ways of cutting. */
class SplitterTest {

    private static final String TEXT = "# One\nA b. C d. E f.\n\n# Two\nG h.\n";

    @Test
    void theRulerLosesNothing() {
        assertEquals(Manual.TEXT, String.join("", Splitter.byLength(Manual.TEXT, 100)));
    }

    @Test
    void sentencesStayWhole() {
        assertEquals(List.of("A b. C d.", "E f. G h."), Splitter.bySentences(TEXT, 9, 0));
        assertEquals(List.of("A b. C d.", "C d. E f.", "E f. G h."), Splitter.bySentences(TEXT, 9, 1));
    }

    @Test
    void aSentenceThatIsTooLongIsAPieceOfItsOwn() {
        assertEquals(List.of("A very long sentence.", "Short."), Splitter.bySentences("A very long sentence. Short.", 5, 0));
    }

    @Test
    void eachPieceKeepsItsHeading() {
        assertEquals(List.of("One: A b. C d.", "One: E f.", "Two: G h."), Splitter.byHeadings(TEXT, 9));
    }

    @Test
    void everyAnswerIsInTheManual() {
        assertTrue(Manual.QUESTIONS.stream().allMatch(q -> Exam.complete(Manual.TEXT, q)));
    }
}
