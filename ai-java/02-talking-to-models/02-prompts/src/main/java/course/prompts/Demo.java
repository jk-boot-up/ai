package course.prompts;

import course.prompts.Letters.Letter;
import course.tape.Tape;
import dev.langchain4j.model.ollama.OllamaChatModel;
import java.util.LinkedHashMap;
import java.util.Map;

/** An online shop sorts its letters. The model stays the same, and only the instructions become better. */
public class Demo {

    static final String VAGUE = "Sort this letter.";
    static final String CLEAR = "You sort letters to an online shop. Answer with exactly one word: delivery, damage, bill or question.";
    static final String EXPLAINED = CLEAR + """

            delivery: the parcel is late, lost, or has to go somewhere else.
            damage: something arrived broken or spoiled.
            bill: anything about money that was paid or has to be paid.
            question: the customer wants to know something before buying or visiting.""";
    static final String EXAMPLES = EXPLAINED + """


            Letter: Where is my order? Answer: delivery
            Letter: The glass was broken when I opened the box. Answer: damage
            Letter: Why does the invoice say 30 euros? Answer: bill
            Letter: Do you have this in green? Answer: question""";

    public static void main(String[] args) {
        try (var tape = Tape.open()) {
            var model = OllamaChatModel.builder().baseUrl(tape.url()).modelName("qwen3:1.7b").temperature(0.0).seed(1).think(false).numPredict(60).build();
            String wet = Letters.TEST.get(4).text();

            System.out.println("The letters");
            Letters.TEST.stream().limit(5).forEach(l -> print("%-9s %s", l.department(), l.text()));

            System.out.println("\nA vague wish");
            print("%s", wet);
            String answer = new Sorter(model, VAGUE).raw(wet).replaceAll("\\s+", " ");
            print("the model writes: %s ...", answer.substring(0, Math.min(90, answer.length())));

            System.out.println("\nA clear task");
            print("the model writes: %s", new Sorter(model, CLEAR).raw(wet));

            System.out.println("\nCounting instead of guessing");
            Map<String, String> all = new LinkedHashMap<>();
            all.put("vague", VAGUE);
            all.put("clear", CLEAR);
            all.put("explained", EXPLAINED);
            all.put("with examples", EXAMPLES);
            all.forEach((name, text) -> {
                int[] result = new Sorter(model, text).test(Letters.TEST);
                print("%-14s %2d of 12 right, %2d unusable, %3d words of instructions", name, result[0], result[1], text.split("\\s+").length);
            });

            System.out.println("\nWhat is still wrong");
            for (String name : new String[] {"clear", "explained", "with examples"}) {
                var sorter = new Sorter(model, all.get(name));
                for (Letter l : Letters.TEST) {
                    String said = sorter.sort(l.text());
                    if (!said.equals(l.department())) {
                        print("%-14s says %-9s for: %s", name, said, l.text());
                    }
                }
            }
        }
    }

    private static void print(String text, Object... values) {
        System.out.println("  " + text.formatted(values));
    }
}
