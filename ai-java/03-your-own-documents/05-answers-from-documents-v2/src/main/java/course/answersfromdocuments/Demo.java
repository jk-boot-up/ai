package course.answersfromdocuments;

import course.tape.Tape;
import dev.langchain4j.model.ollama.OllamaChatModel;
import dev.langchain4j.model.ollama.OllamaEmbeddingModel;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/** The staff handbook again. The library looks up the pages by itself, before the model answers. */
public class Demo {

    static final String FRANCE = "What is the capital of France?";

    /** Questions, and what must be in a right answer. */
    static final Map<String, String> QUESTIONS = new LinkedHashMap<>();

    static {
        QUESTIONS.put("How many days of holiday do I get?", "27");
        QUESTIONS.put("Can I bring my dog?", "agree");
        QUESTIONS.put("I feel terrible today. What do I have to do?", "nine");
        QUESTIONS.put("How much may a hotel cost?", "120");
        QUESTIONS.put("My phone is gone!", "4455");
        QUESTIONS.put("Does the company pay for my gym?", "says nothing");
    }

    public static void main(String[] args) {
        try (var tape = Tape.open()) {
            var map = OllamaEmbeddingModel.builder().baseUrl(tape.url()).modelName("all-minilm").build();
            var model = OllamaChatModel.builder().baseUrl(tape.url()).modelName("qwen3:1.7b").temperature(0.0).seed(1).think(false).numPredict(100).build();
            var search = Library.search(map, Handbook.PAGES);

            System.out.println("One more line");
            exam(Library.simple(model, search));

            System.out.println("\nThe pages first, then the question");
            exam(Library.careful(model, search));

            System.out.println("\nWhen no page is found");
            print(FRANCE);
            print("  the library passes it on: " + Library.careful(model, search).ask(FRANCE).content().strip());
            print("  we check first: " + Library.answer(Library.careful(model, search), search, FRANCE));

            System.out.println("\nWhat it costs");
            var usage = Library.careful(model, search).ask("Can I bring my dog?").tokenUsage();
            print("read %d pieces, wrote %d".formatted(usage.inputTokenCount(), usage.outputTokenCount()));
        }
    }

    private static void exam(Assistant assistant) {
        int right = 0;
        for (var q : QUESTIONS.entrySet()) {
            var answer = assistant.ask(q.getKey());
            boolean good = answer.content().contains(q.getValue());
            right += good ? 1 : 0;
            print("%-5s %s %s".formatted(good ? "right" : "wrong", q.getKey(), Library.pages(answer.sources())));
            print("      " + answer.content().strip());
        }
        print("%d of %d right".formatted(right, QUESTIONS.size()));
    }

    private static void print(String text) {
        System.out.println("  " + text);
    }
}
