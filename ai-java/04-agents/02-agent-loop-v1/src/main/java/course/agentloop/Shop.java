package course.agentloop;

import java.util.Map;
import java.util.TreeMap;

/** A small lamp shop, in which an order has gone wrong. The agent can only look and act through these methods. */
public class Shop {

    private final Map<String, Integer> stock = new TreeMap<>(Map.of("red lamp", 0, "blue lamp", 4));
    private String agreed = "", sent = "";

    public String order(String number) {
        return number.contains("812") ? "order 812: one red lamp for Ida, parcel P55" : "error: there is no order " + number;
    }

    public String parcel(String number) {
        return number.contains("P55") ? "parcel P55: lost by the carrier, it will not arrive" : "error: there is no parcel " + number + ", the number is written on the order";
    }

    public String stock(String article) {
        return !stock.containsKey(article) ? "error: unknown article, known are " + stock.keySet()
                : "in stock: " + stock.get("red lamp") + " red lamps, " + stock.get("blue lamp") + " blue lamps";
    }

    public String askCustomer(String article) {
        if (stock.getOrDefault(article, 0) < 1) {
            return "error: " + article + " is not in stock, offer something that is";
        }
        agreed = article;
        return "Ida says: yes, the " + article + " is fine, please send it";
    }

    /** Checks by itself whether sending is allowed. It does not rely on the agent. */
    public String send(String article) {
        if (stock.getOrDefault(article, 0) < 1) {
            return "error: " + article + " is not in stock";
        }
        if (!sent.isEmpty()) {
            return "error: a replacement was already sent";
        }
        if (!article.equals(agreed)) {
            return "error: Ida ordered a red lamp, and has not agreed to a " + article + ". Ask her first";
        }
        stock.merge(article, -1, Integer::sum);
        sent = article;
        return article + " is on its way to Ida, parcel P71";
    }

    /** What was really sent, or nothing. This is the truth, whatever the agent says. */
    public String sent() {
        return sent;
    }
}
