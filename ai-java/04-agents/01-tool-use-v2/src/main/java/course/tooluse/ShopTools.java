package course.tooluse;

import dev.langchain4j.agent.tool.Tool;
import java.util.ArrayList;
import java.util.List;
import java.util.stream.Collectors;

/** Opens some methods of the stock to the model. LangChain4j reads the notes above them, and writes the descriptions. */
public class ShopTools {

    /** The articles, as a fixed list. So the model cannot ask for something that does not exist. */
    public enum Article {
        RAKE("rake"), SPADE("spade"), WATERING_CAN("watering can"), WHEELBARROW("wheelbarrow");

        final String name;

        Article(String name) {
            this.name = name;
        }
    }

    private final Stock stock;
    private final List<String> calls = new ArrayList<>();

    public ShopTools(Stock stock) {
        this.stock = stock;
    }

    @Tool("How many pieces of an article are in the shop")
    public String count(Article article) {
        return note("count " + article, stock.count(article.name));
    }

    /** One line of a shopping list. */
    public record Line(Article article, int pieces) {
    }

    @Tool("The bill for a shopping list: every line, and the total")
    public String bill(List<Line> lines) {
        String each = lines.stream().map(l -> l.pieces() + " x " + l.article().name).collect(Collectors.joining(", "));
        return note("bill " + each, each + ": " + stock.total(lines.stream().collect(Collectors.toMap(l -> l.article().name, Line::pieces, Integer::sum))) + " euros in total");
    }

    private String note(String call, String result) {
        calls.add(call + " -> " + result);
        return result;
    }

    /** What was called since the last time somebody looked. */
    List<String> calls() {
        var copy = List.copyOf(calls);
        calls.clear();
        return copy;
    }
}
