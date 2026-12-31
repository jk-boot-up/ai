package course.callingamodel;

import course.callingamodel.Model.Answer;
import course.callingamodel.Model.Message;
import course.tape.Tape;
import java.io.IOException;
import java.util.List;

/** The website of a small bookshop asks a language model for the first time. */
public class Demo {

    static final String RULES = "You are the helper of a small bookshop. Answer in one short sentence.";

    public static void main(String[] args) throws Exception {
        try (var tape = Tape.open(); var model = new Model(tape.url(), "qwen3:1.7b")) {
            System.out.println("A question and an answer");
            var question = new Message("user", "Which book would you give to a child who loves the sea? Answer in one short sentence.");
            Answer answer = model.ask(List.of(question));
            print(question.content());
            print(answer.text());

            System.out.println("\nWhat was sent");
            print("model     the name of the small model on this computer");
            print("messages  user: Which book would you give ...");
            print("options   temperature 0, seed 1");
            print("read %d pieces, wrote %d".formatted(answer.read(), answer.written()));

            System.out.println("\nRules first");
            print("without: " + model.ask(List.of(new Message("user", "Do you have umbrellas?"))).text().lines().findFirst().orElse(""));
            print("with:    " + model.ask(List.of(new Message("system", RULES), new Message("user", "Do you have umbrellas?"))).text());

            System.out.println("\nIt remembers nothing");
            var name = new Message("user", "My name is Olga, and I love books about the sea.");
            var ask = new Message("user", "What is my name?");
            Answer hello = model.ask(List.of(new Message("system", RULES), name));
            print("told it the name: " + hello.text());
            print("asked anew:       " + model.ask(List.of(new Message("system", RULES), ask)).text());
            Answer all = model.ask(List.of(new Message("system", RULES), name, new Message("assistant", hello.text()), ask));
            print("all sent along:   " + all.text());
            print("read %d pieces at first, and %d with everything sent along".formatted(hello.read(), all.read()));

            System.out.println("\nWhen it goes wrong");
            try (var wrong = new Model(tape.url(), "no-such-model")) {
                wrong.ask(List.of(ask));
            } catch (IOException e) {
                print(e.getMessage());
            }
        }
    }

    private static void print(String text) {
        System.out.println("  " + text);
    }
}
