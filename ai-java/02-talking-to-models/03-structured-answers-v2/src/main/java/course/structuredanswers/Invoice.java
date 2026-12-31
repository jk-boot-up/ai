package course.structuredanswers;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.util.ArrayList;
import java.util.List;

/** An invoice as the bookkeeping needs it. It knows by itself what is wrong with it. */
public record Invoice(String seller, LocalDate date, List<Item> items, BigDecimal total) {

    /** One line of the invoice. */
    public record Item(String name, int count, BigDecimal price) {

        BigDecimal sum() {
            return price.multiply(BigDecimal.valueOf(count));
        }
    }

    /** Everything that a person should look at. The original text is needed to notice inventions. */
    public List<String> problems(String original) {
        var problems = new ArrayList<String>();
        if (date == null) {
            problems.add("the date is missing");
        } else if (!original.contains(String.valueOf(date.getYear()))) {
            problems.add("the year " + date.getYear() + " is not in the text");
        }
        for (Item item : items) {
            if (!original.contains(item.price().toPlainString())) {
                problems.add("the price " + item.price() + " is not in the text");
            }
        }
        BigDecimal sum = items.stream().map(Item::sum).reduce(BigDecimal.ZERO, BigDecimal::add);
        if (sum.compareTo(total) != 0) {
            problems.add("the items make " + sum + ", but the total says " + total);
        }
        return problems;
    }
}
