package course.toolprotocol;

import java.io.IOException;
import java.nio.file.Path;
import java.util.List;
import java.util.Map;

/** The town library opens its catalogue to every assistant, whoever has built it. */
public class Demo {

    static final List<String> LIBRARY = List.of(Path.of(System.getProperty("java.home"), "bin", "java").toString(), "-Xmx64m", "-cp", System.getProperty("java.class.path"), Server.class.getName());

    public static void main(String[] args) throws IOException {
        System.out.println("Getting to know each other");
        try (var client = new Client(LIBRARY, Demo::print)) {
            System.out.println("\nWhat can you do?");
            client.tools();

            System.out.println("\nUsing it");
            client.call("find_book", Map.of("word", "whale"));
        }

        System.out.println("\nThe assistant only knows the protocol");
        try (var client = new Client(LIBRARY, text -> { })) {
            client.tools().forEach(Demo::print);
            for (String word : List.of("whale", "keller", "dragon")) {
                print(word + " -> " + client.call("find_book", Map.of("word", word)));
            }

            System.out.println("\nWhen something is wrong");
            print("without a word -> " + client.call("find_book", Map.of()));
            try {
                client.call("burn_book", Map.of("word", "whale"));
            } catch (IOException e) {
                print("burn_book -> " + e.getMessage());
            }
        }
    }

    private static void print(String text) {
        System.out.println("  " + text);
    }
}
