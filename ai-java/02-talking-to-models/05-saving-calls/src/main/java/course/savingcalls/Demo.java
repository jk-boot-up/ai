package course.savingcalls;

import course.tape.Tape;
import dev.langchain4j.data.message.SystemMessage;
import dev.langchain4j.data.message.UserMessage;
import dev.langchain4j.model.ollama.OllamaChatModel;
import dev.langchain4j.model.ollama.OllamaEmbeddingModel;
import dev.langchain4j.store.embedding.CosineSimilarity;
import java.util.List;
import java.util.concurrent.atomic.AtomicInteger;

/** A swimming pool gets the same questions every day, and does not want to pay for the same answers every day. */
public class Demo {

    static final String FACTS = """
            You answer for a swimming pool, in one short sentence, only with these facts.
            Open on Saturday from 9 to 20, on Sunday from 10 to 18. Closed on Monday.
            A ticket costs 6 euros for adults and 3 euros for children. Dogs are not allowed.""";

    static final List<String> DAY = List.of(
            "What does a ticket cost?",
            "When do you open on Saturday?",
            "what does a ticket cost",
            "Are dogs allowed?",
            "How much is a ticket?",
            "When do you open on Sunday?",
            "What does a ticket cost?",
            "Can I bring my dog?",
            "When do you open on Saturday?",
            "What is the price of a ticket?");

    public static void main(String[] args) {
        try (var tape = Tape.open()) {
            var model = OllamaChatModel.builder().baseUrl(tape.url()).modelName("qwen3:1.7b").temperature(0.0).seed(1).think(false).numPredict(60).build();
            var map = OllamaEmbeddingModel.builder().baseUrl(tape.url()).modelName("all-minilm").build();
            var calls = new AtomicInteger();
            Answers asking = question -> {
                calls.incrementAndGet();
                return model.chat(SystemMessage.from(FACTS), UserMessage.from(question)).aiMessage().text().strip();
            };

            System.out.println("Always asking");
            DAY.stream().limit(4).forEach(q -> print("%-32s %s", q, asking.to(q)));
            calls.set(0);
            DAY.forEach(asking::to);
            print("%d questions, %d calls", DAY.size(), calls.get());

            System.out.println("\nThe same question");
            calls.set(0);
            var same = new SameQuestion(asking, 100);
            DAY.forEach(same::to);
            print("%d questions, %d calls, %d saved", DAY.size(), calls.get(), same.saved());

            System.out.println("\nHow similar are they?");
            compare(map, "What does a ticket cost?", "How much is a ticket?");
            compare(map, "Are dogs allowed?", "Can I bring my dog?");
            compare(map, "When do you open on Saturday?", "When do you open on Sunday?");
            compare(map, "When do you open on Saturday?", "What does a ticket cost?");

            System.out.println("\nA similar question");
            for (double enough : new double[] {0.95, 0.80, 0.60}) {
                calls.set(0);
                var similar = new SimilarQuestion(asking, map, enough);
                int wrong = 0;
                for (String q : DAY) {
                    String answer = similar.to(q);
                    boolean sunday = q.contains("Sunday");
                    if (sunday && !answer.contains("10")) {
                        wrong++;
                        print("near enough at %.2f: %s %s", enough, q, answer);
                    }
                }
                print("near enough at %.2f: %d calls, %d saved, %d wrong", enough, calls.get(), similar.saved(), wrong);
            }
        }
    }

    private static void compare(OllamaEmbeddingModel map, String a, String b) {
        print("%.2f  %s  /  %s", CosineSimilarity.between(map.embed(a).content(), map.embed(b).content()), a, b);
    }

    private static void print(String text, Object... values) {
        System.out.println("  " + text.formatted(values));
    }
}
