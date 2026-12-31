package course.evaluation;

import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Random;

/** Questions with known answers, and the arithmetic to compare two versions fairly. */
final class Exam {

    /** A question, and what must be in a right answer. */
    static final Map<String, String> QUESTIONS = new LinkedHashMap<>();

    static final String NO = "says nothing";

    static {
        QUESTIONS.put("How many days of holiday do I get?", "27");
        QUESTIONS.put("How many days of holiday are there in the first year?", "25");
        QUESTIONS.put("Until when can I use holidays that are left over?", "March");
        QUESTIONS.put("When do I have to call if I am ill?", "nine");
        QUESTIONS.put("From which day on do I need a note from the doctor?", "third");
        QUESTIONS.put("How many days a week can I work at home?", "two");
        QUESTIONS.put("On which day is everybody in the office?", "Wednesday");
        QUESTIONS.put("How early do I tell my team that I will be at home?", "one day");
        QUESTIONS.put("How much may a hotel cost?", "120");
        QUESTIONS.put("In which class do I travel by train?", "second");
        QUESTIONS.put("How long do I have for handing in receipts?", "30");
        QUESTIONS.put("When do I get a new laptop?", "four");
        QUESTIONS.put("My phone is gone!", "4455");
        QUESTIONS.put("How much does the company pay for a bicycle?", "600");
        QUESTIONS.put("How often can I get a bicycle?", "three years");
        QUESTIONS.put("Can I bring my dog?", "agree");
        QUESTIONS.put("On which floor are dogs allowed?", "ground");
        QUESTIONS.put("Does the company pay for my gym?", NO);
        QUESTIONS.put("Is there a kindergarten?", NO);
        QUESTIONS.put("Can I bring my cat?", NO);
        QUESTIONS.put("What does lunch cost?", NO);
        QUESTIONS.put("How much is the pay rise this year?", NO);
        QUESTIONS.put("Can I park my car here?", NO);
        QUESTIONS.put("Who is the boss of the company?", NO);
    }

    private Exam() {
    }

    static boolean right(String answer, String expected) {
        return answer.contains(expected);
    }

    static long count(boolean[] results) {
        long right = 0;
        for (boolean r : results) {
            right += r ? 1 : 0;
        }
        return right;
    }

    /** Draws small exams at random from the large one. How often does the new version look better, equal, or worse? */
    static int[] smallExams(boolean[] old, boolean[] fresh, int size, int times, long seed) {
        var random = new Random(seed);
        var result = new int[3];
        for (int t = 0; t < times; t++) {
            int difference = 0;
            for (int i = 0; i < size; i++) {
                int q = random.nextInt(old.length);
                difference += (fresh[q] ? 1 : 0) - (old[q] ? 1 : 0);
            }
            result[difference > 0 ? 0 : difference == 0 ? 1 : 2]++;
        }
        return result;
    }

    /** The questions where the first one is right, and the second one is wrong. */
    static List<String> only(boolean[] first, boolean[] second) {
        var questions = List.copyOf(new java.util.ArrayList<>(QUESTIONS.keySet()));
        return java.util.stream.IntStream.range(0, first.length).filter(i -> first[i] && !second[i]).mapToObj(questions::get).toList();
    }
}
