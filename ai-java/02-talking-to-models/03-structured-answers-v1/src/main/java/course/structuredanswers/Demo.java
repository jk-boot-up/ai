package course.structuredanswers;

import course.tape.Tape;
import java.util.List;

/** A carpenter's bookkeeping gets invoices by mail, and wants them as Java records. */
public class Demo {

    public static void main(String[] args) throws Exception {
        try (var tape = Tape.open(); var reader = new Reader(tape.url())) {
            System.out.println("The mail");
            Mail.GOOD.lines().forEach(Demo::print);

            System.out.println("\nJust asking");
            String free = reader.ask("Read the invoice out of the mail.", Mail.GOOD, false);
            free.lines().filter(t -> !t.isBlank()).limit(6).forEach(Demo::print);

            System.out.println("\nWith a form");
            show(reader.read(Mail.GOOD));

            System.out.println("\nChecking");
            for (var mail : List.of(Mail.GOOD, Mail.WRONG_SUM, Mail.NO_DATE)) {
                Invoice invoice = reader.read(mail);
                List<String> problems = invoice.problems(mail);
                print("%-13s %s".formatted(invoice.seller(), problems.isEmpty() ? "goes into the books" : "to a person: " + String.join(", ", problems)));
            }

            System.out.println("\nThe other two");
            show(reader.read(Mail.WRONG_SUM));
            show(reader.read(Mail.NO_DATE));
        }
    }

    private static void show(Invoice i) {
        print("%s, %s, total %s".formatted(i.seller(), i.date() == null ? "no date" : i.date(), i.total()));
        i.items().forEach(item -> print("  %d x %s at %s".formatted(item.count(), item.name(), item.price())));
    }

    private static void print(String text) {
        System.out.println("  " + text);
    }
}
