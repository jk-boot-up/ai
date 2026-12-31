package course.betterretrieval;

import course.tape.Tape;
import dev.langchain4j.model.ollama.OllamaChatModel;
import dev.langchain4j.model.ollama.OllamaEmbeddingModel;
import java.io.IOException;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.logging.Level;
import java.util.logging.Logger;

/** Customers of a tool shop ask with exact numbers, or with other words. One search alone is not good at both. */
public class Demo {

    /** Lucene reports here that it could be a little faster with an experimental part of Java. We do not need that. */
    private static final Logger QUIET = Logger.getLogger("org.apache.lucene.internal.vectorization.VectorizationProvider");

    public static void main(String[] args) throws IOException {
        QUIET.setLevel(Level.OFF);
        try (var tape = Tape.open()) {
            var map = OllamaEmbeddingModel.builder().baseUrl(tape.url()).modelName("all-minilm").build();
            var model = OllamaChatModel.builder().baseUrl(tape.url()).modelName("qwen3:1.7b").temperature(0.0).seed(1).think(false).numPredict(12).build();
            var words = new WordFinder(Shelf.PAGES);
            var meaning = new MeaningFinder(map, Shelf.PAGES);
            var both = new BothFinder(words, meaning);
            Map<String, Finder> all = new LinkedHashMap<>();
            all.put("words", words);
            all.put("meaning", meaning);
            all.put("both", both);
            all.put("both, then a judge", new Judge(both, model, Shelf.PAGES, 3));

            System.out.println("Each has a weakness");
            for (String question : Shelf.QUESTIONS.keySet()) {
                print("%-56s words: %-5s  meaning: %s", question, good(words, question), good(meaning, question));
            }

            System.out.println("\nTogether");
            all.forEach((name, finder) -> print("%-20s %2d of 16 in first place, %2d of 16 among the first three", name,
                    finder.right(Shelf.QUESTIONS, 1), finder.right(Shelf.QUESTIONS, 3)));

            System.out.println("\nWhat is still wrong");
            for (String name : List.of("both", "both, then a judge")) {
                Shelf.QUESTIONS.forEach((question, page) -> {
                    var first = all.get(name).find(question, 1);
                    if (!Shelf.name(first.getFirst()).equals(page)) {
                        print("%-20s %s -> %s", name, question, Shelf.name(first.getFirst()));
                    }
                });
            }
        }
    }

    private static String good(Finder finder, String question) {
        return finder.right(Map.of(question, Shelf.QUESTIONS.get(question)), 1) == 1 ? "right" : "wrong";
    }

    private static void print(String text, Object... values) {
        System.out.println("  " + text.formatted(values));
    }
}
