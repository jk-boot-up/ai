package course.chatandstreaming;

import course.tape.Tape;
import dev.langchain4j.model.ollama.OllamaChatModel;
import dev.langchain4j.model.ollama.OllamaStreamingChatModel;
import java.util.ArrayList;
import java.util.List;
import java.util.function.UnaryOperator;

/** A travel desk that shows its answers word by word, and does not forget what was said at the beginning. */
public class Demo {

    static final String RULES = "You are a travel desk. Answer in one short sentence.";
    static final List<String> QUESTIONS = List.of(
            "I am Ida, I am afraid of flying, and I would like to go to Rome.",
            "How long does the train take from Vienna?",
            "What should I eat there?",
            "Which month is not too hot?",
            "Is there a nice park?",
            "What is my name, and what am I afraid of?");

    public static void main(String[] args) {
        try (var tape = Tape.open()) {
            var model = OllamaStreamingChatModel.builder().baseUrl(tape.url()).modelName("qwen3:1.7b").temperature(0.0).seed(1).think(false).numPredict(80).build();
            var writer = OllamaChatModel.builder().baseUrl(tape.url()).modelName("qwen3:1.7b").temperature(0.0).seed(1).think(false).numPredict(60).build();
            UnaryOperator<String> summarise = text -> writer.chat(
                    "Who is the customer? Write one sentence of at most 20 words with the name, the fear and the wishes.\n\n" + text).strip();

            System.out.println("Word by word");
            var pieces = new ArrayList<String>();
            new Desk(model, new ShortMemory(RULES, 100, summarise)).ask("What is Rome famous for?", pieces::add);
            print("the pieces: " + String.join("|", pieces.subList(0, 8)) + "| ...");
            print("%d pieces, and the first one can be shown at once".formatted(pieces.size()));
            print("complete: " + String.join("", pieces).strip());

            System.out.println("\nEverything is sent along");
            talk(model, new ShortMemory(RULES, 100, summarise));

            System.out.println("\nOnly the last two");
            talk(model, new ShortMemory(RULES, 2, text -> ""));

            System.out.println("\nThe last two, and a note");
            var memory = new ShortMemory(RULES, 2, summarise);
            talk(model, memory);
            print("the note: " + memory.note());
        }
    }

    private static void talk(OllamaStreamingChatModel model, ShortMemory memory) {
        var desk = new Desk(model, memory);
        var read = new ArrayList<String>();
        String last = "";
        for (String question : QUESTIONS) {
            var response = desk.ask(question, piece -> { });
            read.add(String.valueOf(response.tokenUsage().inputTokenCount()));
            last = response.aiMessage().text().strip();
        }
        print("pieces read: " + String.join(", ", read));
        print("at the end: " + last);
    }

    private static void print(String text) {
        System.out.println("  " + text);
    }
}
