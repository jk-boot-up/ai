package course.evaluation;

import course.tape.Tape;
import dev.langchain4j.data.message.SystemMessage;
import dev.langchain4j.data.message.UserMessage;
import dev.langchain4j.model.ollama.OllamaChatModel;
import dev.langchain4j.model.ollama.OllamaEmbeddingModel;
import java.util.ArrayList;
import java.util.List;
import java.util.function.UnaryOperator;

/** Somebody says that the new version of the assistant is better. Is it? */
public class Demo {

    public static void main(String[] args) {
        try (var tape = Tape.open()) {
            var map = OllamaEmbeddingModel.builder().baseUrl(tape.url()).modelName("all-minilm").build();
            var model = OllamaChatModel.builder().baseUrl(tape.url()).modelName("qwen3:1.7b").temperature(0.0).seed(1).think(false).numPredict(60).build();
            var assistant = new Assistant(map, model, Handbook.PAGES);

            System.out.println("Trying it once");
            String hotel = "How much may a hotel cost?";
            print("old: %s", assistant.old(hotel));
            print("new: %s", assistant.fresh(hotel));

            System.out.println("\nThe same exam for both");
            List<String> oldAnswers = answers(assistant::old), newAnswers = answers(assistant::fresh);
            boolean[] old = grade(oldAnswers), fresh = grade(newAnswers);
            print("old: %d of 24 right", Exam.count(old));
            print("new: %d of 24 right", Exam.count(fresh));

            System.out.println("\nBetter and worse");
            Exam.only(fresh, old).forEach(q -> print("better now: %s", q));
            Exam.only(old, fresh).forEach(q -> print("worse now:  %s", q));

            System.out.println("\nWith fewer questions");
            for (int size : new int[] {3, 6, 12, 24}) {
                int[] seen = Exam.smallExams(old, fresh, size, 1000, 1);
                print("%2d questions: the new one looks better in %3d of 1000 exams, equal in %3d, worse in %3d", size, seen[0], seen[1], seen[2]);
            }

            System.out.println("\nA model as the teacher");
            int agree = 0, tooKind = 0, tooStrict = 0;
            var questions = new ArrayList<>(Exam.QUESTIONS.keySet());
            for (int i = 0; i < questions.size(); i++) {
                String verdict = model.chat(SystemMessage.from("You check an answer. The right answer must contain: " + Exam.QUESTIONS.get(questions.get(i)) + ". Write only right or wrong."),
                        UserMessage.from("Question: " + questions.get(i) + "\nAnswer: " + oldAnswers.get(i))).aiMessage().text().toLowerCase(java.util.Locale.ROOT);
                boolean says = verdict.contains("right");
                agree += says == old[i] ? 1 : 0;
                tooKind += says && !old[i] ? 1 : 0;
                tooStrict += !says && old[i] ? 1 : 0;
            }
            print("the teacher agrees with us %d times of 24, is too kind %d times, and too strict %d times", agree, tooKind, tooStrict);
        }
    }

    private static List<String> answers(UnaryOperator<String> version) {
        return Exam.QUESTIONS.keySet().stream().map(version).toList();
    }

    private static boolean[] grade(List<String> answers) {
        var expected = List.copyOf(Exam.QUESTIONS.values());
        var results = new boolean[answers.size()];
        for (int i = 0; i < results.length; i++) {
            results[i] = Exam.right(answers.get(i), expected.get(i));
        }
        return results;
    }

    private static void print(String text, Object... values) {
        System.out.println("  " + text.formatted(values));
    }
}
