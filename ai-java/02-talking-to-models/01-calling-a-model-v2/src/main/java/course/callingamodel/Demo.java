package course.callingamodel;

import course.tape.Tape;
import dev.langchain4j.data.message.UserMessage;
import dev.langchain4j.exception.ModelNotFoundException;
import dev.langchain4j.model.chat.response.ChatResponse;

/** The bookshop again. This time, a library writes the messages, remembers the conversation, and reads the answer. */
public class Demo {

    public static void main(String[] args) {
        try (var tape = Tape.open()) {
            var model = Shop.model(tape.url(), "qwen3:1.7b");

            System.out.println("One line");
            print("the sea: " + model.chat("Which book would you give to a child who loves the sea? Answer in one short sentence."));

            System.out.println("\nThe details, if you want them");
            ChatResponse response = model.chat(UserMessage.from("Which book would you give to a child who loves the sea? Answer in one short sentence."));
            print("read %d pieces, wrote %d, ended with %s".formatted(
                    response.tokenUsage().inputTokenCount(), response.tokenUsage().outputTokenCount(), response.finishReason()));

            System.out.println("\nThe model behind a Java interface");
            Clerk clerk = Shop.clerk(model);
            print("umbrellas: " + clerk.answer("visitor", "Do you have umbrellas?"));

            System.out.println("\nIt remembers, customer by customer");
            print("Olga: " + clerk.answer("olga", "My name is Olga, and I love books about the sea."));
            print("Ben:  " + clerk.answer("ben", "My name is Ben, and I love books about space."));
            print("Olga asks for her name: " + clerk.answer("olga", "What is my name?"));
            print("Ben asks for his name:  " + clerk.answer("ben", "What is my name?"));

            System.out.println("\nTesting without a model");
            Clerk fake = (customer, question) -> "Of course, " + customer + "!";
            print("the page shows: " + page(fake, "olga"));
            print("no model was asked, and it took no time");

            System.out.println("\nWhen it goes wrong");
            try {
                Shop.model(tape.url(), "no-such-model").chat("Hello");
            } catch (ModelNotFoundException e) {
                print(e.getClass().getSimpleName() + ": the program can react to it");
            }
        }
    }

    /** Any other part of the shop only knows the interface. */
    static String page(Clerk clerk, String customer) {
        return "Our helper says: " + clerk.answer(customer, "Can you help me?");
    }

    private static void print(String text) {
        System.out.println("  " + text);
    }
}
