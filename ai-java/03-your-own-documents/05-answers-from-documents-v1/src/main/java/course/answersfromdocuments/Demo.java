package course.answersfromdocuments;

import course.tape.Tape;
import java.util.List;
import java.util.stream.Collectors;

/** The staff handbook answers questions, and names the page. */
public class Demo {

    static final List<String> QUESTIONS = List.of("How many days of holiday do I get?", "Can I bring my dog?", "I feel terrible today. What do I have to do?",
            "How much may a hotel cost?", "My phone is gone!", "Does the company pay for my gym?");

    public static void main(String[] args) throws Exception {
        try (var tape = Tape.open(); var models = new Ollama(tape.url())) {
            System.out.println("Without the handbook");
            for (String question : QUESTIONS.subList(0, 2)) {
                print(question);
                print("  " + models.write("You answer questions of the staff of a company, in one short sentence.", question));
            }

            System.out.println("\nLooking it up");
            var assistant = new Assistant(models, Handbook.PAGES, 0.2);
            for (String question : QUESTIONS) {
                print("%-46s %s".formatted(question, assistant.lookUp(question, 2).stream()
                        .map(n -> "page %d %.2f".formatted(n.page().number(), n.similarity())).collect(Collectors.joining(", "))));
            }

            System.out.println("\nWhat the model gets to read");
            Assistant.prompt(assistant.ask(QUESTIONS.get(1)).pages()).lines().forEach(Demo::print);

            System.out.println("\nWith the handbook");
            for (String question : QUESTIONS) {
                var answer = assistant.ask(question);
                print(question);
                print("  %s (%s)".formatted(answer.text(), answer.pages().isEmpty() ? "no page fits"
                        : "read: " + answer.pages().stream().map(p -> "page " + p.number()).collect(Collectors.joining(", "))));
            }
        }
    }

    private static void print(String text) {
        System.out.println("  " + text);
    }
}
