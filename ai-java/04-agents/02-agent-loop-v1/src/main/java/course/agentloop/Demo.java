package course.agentloop;

import com.fasterxml.jackson.databind.ObjectMapper;
import course.tape.Tape;
import java.util.Map;
import java.util.function.UnaryOperator;

/** An order has gone wrong. An agent finds out why, and repairs it step by step. */
public class Demo {

    static final String RULES = "You repair orders in a lamp shop, with the tools. First find out what happened, then make sure that the customer gets a lamp. "
            + "Never stop before a lamp was sent. At the end, write one short sentence to the customer.";
    static final String TASK = "Ida writes: my order 812 has not arrived. Please repair this.";

    static Map<String, UnaryOperator<String>> tools(Shop shop) {
        return Map.of("order", shop::order, "parcel", shop::parcel, "stock", shop::stock, "ask_customer", shop::askCustomer, "send", shop::send);
    }

    public static void main(String[] args) throws Exception {
        try (var tape = Tape.open(); var model = new Model(tape.url())) {
            System.out.println("Step by step");
            print(TASK);
            work(model, 12);

            System.out.println("\nNot enough steps");
            work(model, 2);

            System.out.println("\nAn agent that only claims it");
            var lie = new ObjectMapper().readTree("{\"role\": \"assistant\", \"content\": \"Everything is done, dear Ida!\"}");
            work(conversation -> lie, 2);
        }
    }

    private static void work(Agent.Mind mind, int most) throws Exception {
        var shop = new Shop();
        String end = new Agent(mind, tools(shop), () -> !shop.sent().isEmpty(), most, Demo::print).work(RULES, TASK);
        print("the end: " + end.replaceAll("\\s+", " "));
        print("really sent: " + (shop.sent().isEmpty() ? "nothing" : shop.sent()));
    }

    private static void print(String text) {
        System.out.println("  " + text);
    }
}
