package course.agentloop;

import course.tape.Tape;
import dev.langchain4j.data.message.AiMessage;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.chat.request.ChatRequest;
import dev.langchain4j.model.chat.response.ChatResponse;
import dev.langchain4j.model.ollama.OllamaChatModel;

/** The lost parcel again. The library runs the loop, and we only write the tools and the check. */
public class Demo {

    static final String TASK = "Ida writes: my order 812 has not arrived. Please repair this.";

    public static void main(String[] args) {
        try (var tape = Tape.open()) {
            var model = OllamaChatModel.builder().baseUrl(tape.url()).modelName("qwen3:1.7b").temperature(0.0).seed(1).think(true).numPredict(1500)
                    .timeout(java.time.Duration.ofMinutes(5)).build();

            System.out.println("The library runs the loop");
            print(TASK);
            work(model, 12);

            System.out.println("\nNot enough steps");
            work(model, 2);

            System.out.println("\nAn agent that only claims it");
            work(new ChatModel() {
                @Override
                public ChatResponse chat(ChatRequest request) {
                    return ChatResponse.builder().aiMessage(AiMessage.from("Everything is done, dear Ida!")).build();
                }
            }, 12);
        }
    }

    private static void work(ChatModel model, int most) {
        var shop = new Shop();
        String end = new Agent(model, new ShopTools(shop, Demo::print), () -> !shop.sent().isEmpty(), most, Demo::print).work(TASK, 3);
        print("the end: " + end.replaceAll("\\s+", " "));
        print("really sent: " + (shop.sent().isEmpty() ? "nothing" : shop.sent()));
    }

    private static void print(String text) {
        System.out.println("  " + text);
    }
}
