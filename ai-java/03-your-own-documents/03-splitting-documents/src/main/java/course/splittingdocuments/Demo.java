package course.splittingdocuments;

import course.tape.Tape;
import dev.langchain4j.model.ollama.OllamaEmbeddingModel;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/** The manual of a coffee machine is cut into pieces, so that a search can find the right one. */
public class Demo {

    public static void main(String[] args) {
        try (var tape = Tape.open()) {
            var map = OllamaEmbeddingModel.builder().baseUrl(tape.url()).modelName("all-minilm").build();
            var question = Manual.QUESTIONS.get(1);

            System.out.println("The question");
            print(question.text());

            System.out.println("\nCut with the ruler");
            print(new Exam(map, Splitter.byLength(Manual.TEXT, 200)).find(question.text()).replace('\n', ' '));

            System.out.println("\nWhole sentences");
            print(new Exam(map, Splitter.bySentences(Manual.TEXT, 200, 1)).find(question.text()));

            System.out.println("\nWith the heading");
            print(new Exam(map, Splitter.byHeadings(Manual.TEXT, 300)).find(question.text()));

            System.out.println("\nThe exam");
            Map<String, List<String>> all = new LinkedHashMap<>();
            all.put("ruler, 100 letters", Splitter.byLength(Manual.TEXT, 100));
            all.put("ruler, 200 letters", Splitter.byLength(Manual.TEXT, 200));
            all.put("sentences, 200", Splitter.bySentences(Manual.TEXT, 200, 0));
            all.put("sentences, 200, repeated", Splitter.bySentences(Manual.TEXT, 200, 1));
            all.put("headings, 300", Splitter.byHeadings(Manual.TEXT, 300));
            all.put("everything in one piece", List.of(Manual.TEXT));
            all.forEach((name, pieces) -> print("%-26s %2d of %4.0f letters: %d of 6 answers complete".formatted(name, pieces.size(),
                    pieces.stream().mapToInt(String::length).average().orElse(0), new Exam(map, pieces).right(Manual.QUESTIONS))));

            System.out.println("\nWhat is still missing");
            var best = new Exam(map, Splitter.byHeadings(Manual.TEXT, 300));
            for (var q : Manual.QUESTIONS) {
                String piece = best.find(q.text());
                if (!Exam.complete(piece, q)) {
                    print(q.text());
                    print("found: " + piece);
                }
            }
        }
    }

    private static void print(String text) {
        System.out.println("  " + text);
    }
}
