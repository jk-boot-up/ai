package course.tooluse;

import course.tape.Tape;
import dev.langchain4j.agent.tool.ToolSpecifications;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.ollama.OllamaChatModel;
import dev.langchain4j.service.AiServices;
import java.util.List;

/** The garden shop again. A note above a Java method is enough, and the model may ask for it. */
public class Demo {

    static Helper helper(ChatModel model, ShopTools tools) {
        return AiServices.builder(Helper.class).chatModel(model).tools(tools).maxToolCallingRoundTrips(4).build();
    }

    public static void main(String[] args) {
        try (var tape = Tape.open()) {
            var model = OllamaChatModel.builder().baseUrl(tape.url()).modelName("qwen3:1.7b").temperature(0.0).seed(1).think(true).numPredict(2000).build();
            var tools = new ShopTools(new Stock());
            var helper = helper(model, tools);

            System.out.println("A note above the method");
            ToolSpecifications.toolSpecificationsFrom(ShopTools.class).stream().sorted((a, b) -> a.name().compareTo(b.name()))
                    .forEach(t -> print("%s: %s %s".formatted(t.name(), t.description(), t.parameters().properties().keySet())));

            System.out.println("\nThe model asks, and Java answers");
            for (String question : List.of("How many rakes do you have?", "Do you have a spade for me?", "What do 14 watering cans cost?", "What do 3 rakes and 2 wheelbarrows cost?")) {
                String answer = helper.ask(question).strip().replaceAll("\\s+", " ");
                print(question);
                tools.calls().forEach(c -> print("  Java: " + c));
                print("  " + answer);
            }
        }
    }

    private static void print(String text) {
        System.out.println("  " + text);
    }
}
