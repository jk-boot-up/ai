package course.tooluse;

import com.fasterxml.jackson.databind.node.JsonNodeFactory;
import course.tape.Tape;
import course.tooluse.Tool.Parameter;
import java.util.List;
import java.util.Map;

/** A garden shop. The model talks to the customers, and the Java program knows the stock. */
public class Demo {

    static List<Tool> tools(Stock stock) {
        var article = Parameter.oneOf(stock.articles());
        return List.of(
                new Tool("count", "How many pieces of an article are in the shop", Map.of("article", article), a -> stock.count(a.get("article").asText())),
                new Tool("price", "What several pieces of an article cost together", Map.of("article", article, "pieces", Parameter.number()),
                        a -> stock.price(a.get("article").asText(), a.get("pieces").asInt())));
    }

    public static void main(String[] args) throws Exception {
        var tools = tools(new Stock());
        try (var tape = Tape.open(); var alone = new Helper(tape.url(), List.of(), false, Demo::print);
                var hasty = new Helper(tape.url(), tools, false, t -> print("  Java: " + t));
                var helper = new Helper(tape.url(), tools, true, t -> print("  Java: " + t))) {
            System.out.println("Without tools");
            print("How many rakes do you have?");
            print("  " + alone.ask("How many rakes do you have?"));

            System.out.println("\nIn a hurry");
            for (String question : List.of("Do you have a spade for me?", "What do 14 watering cans cost?")) {
                print(question);
                print("  " + hasty.ask(question));
            }

            System.out.println("\nThe model asks, and Java answers");
            for (String question : List.of("How many rakes do you have?", "Do you have a spade for me?", "What do 14 watering cans cost?", "What do 3 rakes and 2 wheelbarrows cost?")) {
                print(question);
                print("  " + helper.ask(question).replaceAll("\\s+", " "));
            }

            System.out.println("\nWhen no tool is needed");
            print("Good morning!");
            print("  " + helper.ask("Good morning!"));

            System.out.println("\nJava checks every wish");
            var json = JsonNodeFactory.instance;
            print("a wish without the pieces: " + tools.get(1).call(json.objectNode().put("article", "rake")));
            print("pieces as a word: " + tools.get(1).call(json.objectNode().put("article", "rake").put("pieces", "many")));
            print("an article that does not exist: " + tools.get(0).call(json.objectNode().put("article", "chainsaw")));
            print("less than nothing: " + tools.get(1).call(json.objectNode().put("article", "rake").put("pieces", -5)));
        }
    }

    private static void print(String text) {
        System.out.println("  " + text);
    }
}
