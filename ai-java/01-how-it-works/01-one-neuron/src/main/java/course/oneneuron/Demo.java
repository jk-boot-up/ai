package course.oneneuron;

import java.util.List;
import java.util.Locale;

/** A café wants to know who will come back, and lets one neuron find it out. */
public class Demo {

    static final List<Customer> CUSTOMERS = List.of(
            new Customer("Ana", 9, false, true), new Customer("Ben", 1, false, false), new Customer("Cleo", 7, true, true),
            new Customer("Dan", 3, true, false), new Customer("Eva", 5, false, true), new Customer("Finn", 2, true, false),
            new Customer("Gus", 8, false, true), new Customer("Hana", 4, true, false), new Customer("Ivo", 3, false, true),
            new Customer("Jule", 6, true, false), new Customer("Kai", 6, false, true), new Customer("Lea", 2, false, false));

    public static void main(String[] args) {
        System.out.println("Twelve guests");
        for (Customer c : CUSTOMERS) {
            print("%-5s %-20s %s", c.name(), habits(c), c.cameBack() ? "came back" : "stayed away");
        }

        System.out.println("\nBefore learning");
        var neuron = new Neuron(2);
        print("chance for Ana: %.0f%%, for Ben: %.0f%%", 100 * chance(neuron, 0), 100 * chance(neuron, 1));
        print("right: %d of 12, surprise %.2f", neuron.right(CUSTOMERS), neuron.surprise(CUSTOMERS));

        System.out.println("\nOne small step");
        neuron.correct(CUSTOMERS.getFirst().numbers(), true, 0.5);
        print("Ana came back, and the neuron had said 50%%");
        print("visits %+.3f, complaint %+.3f, bias %+.3f", neuron.weights()[0], neuron.weights()[1], neuron.bias());
        print("chance for Ana now: %.0f%%", 100 * chance(neuron, 0));

        System.out.println("\nMany small steps");
        neuron = new Neuron(2);
        int done = 0;
        for (int rounds : new int[] {1, 10, 100, 1000}) {
            neuron.learn(CUSTOMERS, rounds - done, 0.5);
            done = rounds;
            print("after %4d rounds: right %2d of 12, surprise %.2f", rounds, neuron.right(CUSTOMERS), neuron.surprise(CUSTOMERS));
        }

        System.out.println("\nWhat it has learned");
        print("one more visit: %+.1f, a complaint: %+.1f, bias %+.1f", neuron.weights()[0] / 10, neuron.weights()[1], neuron.bias());
        print("a complaint costs as much as %.1f visits", -neuron.weights()[1] / (neuron.weights()[0] / 10));

        System.out.println("\nNew guests");
        for (Customer c : List.of(new Customer("Mia", 7, false, true), new Customer("Noah", 5, true, true), new Customer("Olga", 3, false, true))) {
            print("%-5s %-20s %3.0f%%", c.name(), habits(c), 100 * neuron.predict(c.numbers()));
        }
    }

    private static String habits(Customer c) {
        return c.visits() + (c.visits() == 1 ? " visit" : " visits") + (c.complained() ? ", complained" : "");
    }

    private static double chance(Neuron neuron, int customer) {
        return neuron.predict(CUSTOMERS.get(customer).numbers());
    }

    private static void print(String text, Object... values) {
        System.out.println("  " + String.format(Locale.ROOT, text, values));
    }
}
