package course.evaluation;

import static org.junit.jupiter.api.Assertions.assertArrayEquals;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.List;
import org.junit.jupiter.api.Test;

/** The arithmetic of the comparison. No model is needed for that. */
class ExamTest {

    private static boolean[] results(int right) {
        var results = new boolean[Exam.QUESTIONS.size()];
        java.util.Arrays.fill(results, 0, right, true);
        return results;
    }

    @Test
    void countsWhatIsRight() {
        assertEquals(7, Exam.count(results(7)));
        assertTrue(Exam.right("It is 27 days.", "27"));
    }

    @Test
    void equalVersionsAreAlwaysEqual() {
        assertArrayEquals(new int[] {0, 100, 0}, Exam.smallExams(results(9), results(9), 6, 100, 1));
    }

    @Test
    void aHugeLeadIsAlwaysSeen() {
        assertArrayEquals(new int[] {100, 0, 0}, Exam.smallExams(results(0), results(24), 3, 100, 1));
    }

    @Test
    void namesTheQuestionsThatChanged() {
        assertEquals(List.of("How many days of holiday do I get?"), Exam.only(results(1), results(0)));
        assertEquals(List.of(), Exam.only(results(0), results(1)));
    }

    @Test
    void everyExpectedAnswerIsInTheHandbook() {
        String all = Handbook.PAGES.toString();
        assertTrue(Exam.QUESTIONS.values().stream().filter(e -> !e.equals(Exam.NO)).allMatch(e -> all.toLowerCase().contains(e.toLowerCase())
                || List.of("second", "agree").contains(e)));
    }
}
