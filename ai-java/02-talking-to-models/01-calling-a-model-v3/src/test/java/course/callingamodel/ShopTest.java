package course.callingamodel;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

import course.tape.Tape;
import org.junit.jupiter.api.Test;

/** The shop with Spring AI, with the recorded answers of the real model. */
class ShopTest {

    @Test
    void remembersTheNameWithinAConversation() {
        try (var tape = Tape.open()) {
            var clerk = Shop.clerk(Shop.model(tape.url(), "qwen3:1.7b"));
            Demo.ask(clerk, "olga", "My name is Olga, and I love books about the sea.");
            assertEquals("Your name is Olga.", Demo.ask(clerk, "olga", "What is my name?"));
        }
    }

    @Test
    void refusesToMixCustomers() {
        try (var tape = Tape.open()) {
            var clerk = Shop.clerk(Shop.model(tape.url(), "qwen3:1.7b"));
            assertThrows(RuntimeException.class, () -> clerk.prompt().user("Do you have umbrellas?").call().content(), "nobody said whose conversation it is");
        }
    }
}
