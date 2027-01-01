package course.agentloop;

import dev.langchain4j.agent.tool.Tool;
import java.util.function.Consumer;

/** What the agent may do. Every step is written down. */
public class ShopTools {

    /** The lamps, as a fixed list. */
    public enum Lamp {
        RED("red lamp"), BLUE("blue lamp");

        final String name;

        Lamp(String name) {
            this.name = name;
        }
    }

    private final Shop shop;
    private final Consumer<String> log;

    public ShopTools(Shop shop, Consumer<String> log) {
        this.shop = shop;
        this.log = log;
    }

    @Tool("Look at an order: what was ordered, and the number of the parcel")
    public String order(String number) {
        return note("order (" + number + ")", shop.order(number));
    }

    @Tool("Look where a parcel is")
    public String parcel(String number) {
        return note("parcel (" + number + ")", shop.parcel(number));
    }

    @Tool("How many lamps are in stock")
    public String stock(Lamp article) {
        return note("stock (" + article.name + ")", shop.stock(article.name));
    }

    @Tool("Offer the customer another article, and hear whether it is fine")
    public String askCustomer(Lamp article) {
        return note("askCustomer (" + article.name + ")", shop.askCustomer(article.name));
    }

    @Tool("Send an article to the customer")
    public String send(Lamp article) {
        return note("send (" + article.name + ")", shop.send(article.name));
    }

    private String note(String step, String result) {
        log.accept(step);
        log.accept("  -> " + result);
        return result;
    }
}
