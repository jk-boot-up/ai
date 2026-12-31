package course.structuredanswers;

import course.tape.Tape;
import dev.langchain4j.model.chat.Capability;
import dev.langchain4j.model.ollama.OllamaChatModel;
import dev.langchain4j.service.AiServices;
import java.util.List;

/** The bookkeeping again. This time, the form comes from the Java record itself. */
public class Demo {

    static Bookkeeper bookkeeper(String address) {
        var model = OllamaChatModel.builder().baseUrl(address).modelName("qwen3:1.7b").temperature(0.0).seed(1).think(false).numPredict(300)
                .supportedCapabilities(Capability.RESPONSE_FORMAT_JSON_SCHEMA).build();
        return AiServices.create(Bookkeeper.class, model);
    }

    public static void main(String[] args) {
        try (var tape = Tape.open()) {
            Bookkeeper bookkeeper = bookkeeper(tape.url());

            System.out.println("A mail goes in, a record comes out");
            Invoice invoice = bookkeeper.read(Mail.GOOD).toInvoice();
            print("%s, %s, total %s".formatted(invoice.seller(), invoice.date(), invoice.total()));
            invoice.items().forEach(i -> print("  %d x %s at %s".formatted(i.count(), i.name(), i.price())));

            System.out.println("\nChecking stays your job");
            for (var mail : List.of(Mail.GOOD, Mail.WRONG_SUM, Mail.NO_DATE)) {
                Invoice i = bookkeeper.read(mail).toInvoice();
                List<String> problems = i.problems(mail);
                print("%-13s %s".formatted(i.seller(), problems.isEmpty() ? "goes into the books" : "to a person: " + String.join(", ", problems)));
            }

            System.out.println("\nOne of a few answers");
            for (String mail : List.of("Thank you so much for the lovely chairs!", "Please send the invoice again.", "This is the third time I am asking. I have had enough!")) {
                print("%-8s %s".formatted(bookkeeper.mood(mail), mail));
            }
        }
    }

    private static void print(String text) {
        System.out.println("  " + text);
    }
}
