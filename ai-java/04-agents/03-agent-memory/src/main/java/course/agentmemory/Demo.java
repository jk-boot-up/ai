package course.agentmemory;

import course.tape.Tape;
import dev.langchain4j.model.ollama.OllamaChatModel;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Duration;
import java.util.Map;
import java.util.TreeMap;

/** A small café, where the waiter still knows you tomorrow. */
public class Demo {

    public static void main(String[] args) throws IOException {
        Path folder = Files.createTempDirectory("cafe"), file = folder.resolve("notes.json");
        try (var tape = Tape.open()) {
            var base = OllamaChatModel.builder().baseUrl(tape.url()).modelName("qwen3:1.7b").temperature(0.0).seed(1).timeout(Duration.ofMinutes(5))
                    .supportedCapabilities(Waiter.form());
            var quick = base.think(false).numPredict(120).build();
            var thinking = base.think(true).numPredict(2000).build();

            System.out.println("Without notes");
            var waiter = new Waiter(thinking, quick, new Notebook(file));
            say(waiter, "table 4", "Which cake can I eat?");

            System.out.println("\nListening");
            hear(waiter, file, "table 4", "Hello, I am Mara.");
            hear(waiter, file, "table 4", "I am allergic to nuts.");
            hear(waiter, file, "table 4", "I love tea, by the way.");
            hear(waiter, file, "table 4", "Is it going to rain today?");

            System.out.println("\nThe next morning");
            waiter = new Waiter(thinking, quick, new Notebook(file));                        // a new start, and only the file is left
            say(waiter, "table 4", "Which cake can I eat?");
            say(waiter, "table 4", "Do you still know my name?");
            say(waiter, "table 7", "Do you still know my name?");

            System.out.println("\nPeople change");
            hear(waiter, file, "table 4", "I drink coffee now, tea is boring.");
            hear(waiter, file, "table 4", "And I am allergic to apples, too.");
            say(waiter, "table 4", "Which cake can I eat?");

            System.out.println("\nPlease forget me");
            new Notebook(file).forget("table 4");
            print("in the file: " + new Notebook(file).about("table 4"));
        } finally {
            Files.deleteIfExists(file);
            Files.delete(folder);
        }
    }

    private static void say(Waiter waiter, String guest, String message) {
        print(guest + ": " + message);
        print("  waiter: " + waiter.answer(guest, message));
    }

    private static void hear(Waiter waiter, Path file, String guest, String message) throws IOException {
        print(guest + ": " + message);
        boolean news = waiter.listen(guest, message);
        Map<String, String> known = new TreeMap<>(new Notebook(file).about(guest));
        print("  " + (news ? "the notes: " + known : "nothing to write down"));
    }

    private static void print(String text) {
        System.out.println("  " + text);
    }
}
