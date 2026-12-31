package course.callingamodel;

import course.tape.Tape;
import org.springframework.ai.chat.client.ChatClient;
import org.springframework.ai.chat.model.ChatResponse;
import org.springframework.ai.session.advisor.SessionAdvisors;

/** The bookshop once more, for a team that already works with Spring. */
public class Demo {

    public static void main(String[] args) {
        try (var tape = Tape.open()) {
            var model = Shop.model(tape.url(), "qwen3:1.7b");

            System.out.println("One line");
            print("the sea: " + model.call("Which book would you give to a child who loves the sea? Answer in one short sentence."));

            System.out.println("\nA sentence of small steps");
            ChatClient clerk = Shop.clerk(model);
            print("umbrellas: " + ask(clerk, "visitor", "Do you have umbrellas?"));

            System.out.println("\nThe details, if you want them");
            ChatResponse response = clerk.prompt().user("Do you have umbrellas?").advisors(SessionAdvisors.session("another visitor")).call().chatResponse();
            print("read %d pieces, wrote %d, ended with %s".formatted(response.getMetadata().getUsage().getPromptTokens(),
                    response.getMetadata().getUsage().getCompletionTokens(), response.getResult().getMetadata().getFinishReason()));

            System.out.println("\nIt remembers, customer by customer");
            print("Olga: " + ask(clerk, "olga", "My name is Olga, and I love books about the sea."));
            print("Ben:  " + ask(clerk, "ben", "My name is Ben, and I love books about space."));
            print("Olga asks for her name: " + ask(clerk, "olga", "What is my name?"));
            print("Ben asks for his name:  " + ask(clerk, "ben", "What is my name?"));

            System.out.println("\nOther rules for one question");
            print("a pirate: " + clerk.prompt().system("You are a pirate who sells books. Answer in one short sentence.").user("Do you have umbrellas?")
                    .advisors(SessionAdvisors.session("pirate")).call().content());
        }
    }

    static String ask(ChatClient clerk, String customer, String question) {
        return clerk.prompt()
                .user(question)
                .advisors(SessionAdvisors.session(customer))
                .call()
                .content();
    }

    private static void print(String text) {
        System.out.println("  " + text);
    }
}
