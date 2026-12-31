package course.choosingamodel;

import course.tape.Tape;
import dev.langchain4j.model.ollama.OllamaChatModel;
import dev.langchain4j.model.ollama.OllamaEmbeddingModel;

/** Three candidates apply for the job of sorting letters. All take the same exam. */
public class Demo {

    public static void main(String[] args) {
        try (var tape = Tape.open()) {
            var map = OllamaEmbeddingModel.builder().baseUrl(tape.url()).modelName("all-minilm").build();
            var model = OllamaChatModel.builder().baseUrl(tape.url()).modelName("qwen3:1.7b").temperature(0.0).seed(1).think(false).numPredict(10).build();
            Candidate words = new WordList();
            Candidate nearest = new NearestExample(map, Letters.EXAMPLES);
            Candidate large = new LanguageModel(model, Letters.EXAMPLES);

            System.out.println("The exam");
            show("word list", words);
            show("nearest", nearest);
            show("language model", large);

            System.out.println("\nWhat they need");                                // measured once, on a computer with 8 GB
            print("%-15s %4d ms for a letter, %4d MB to download", "word list", 0, 0);
            print("%-15s %4d ms for a letter, %4d MB to download", "nearest", 17, 45);
            print("%-15s %4d ms for a letter, %4d MB to download", "language model", 260, 1359);

            System.out.println("\nWhat the small one is unsure about");
            for (var l : Letters.TEST) {
                var c = nearest.sort(l.text());
                print("%.2f %-9s %-5s %s", c.sure(), c.department(), c.department().equals(l.department()) ? "right" : "wrong", l.text());
            }

            System.out.println("\nThe small one first");
            for (double sure : new double[] {0.05, 0.10, 0.20}) {
                var both = new SmallFirst(nearest, large, sure);
                print("sure from %.2f: %2d of 12 right, %2d passed on", sure, right(both), both.passedOn());
            }
        }
    }

    static int right(Candidate candidate) {
        return (int) Letters.TEST.stream().filter(l -> candidate.sort(l.text()).department().equals(l.department())).count();
    }

    private static void show(String name, Candidate candidate) {
        print("%-15s %2d of 12 right", name, right(candidate));
    }

    private static void print(String text, Object... values) {
        System.out.println("  " + text.formatted(values));
    }
}
