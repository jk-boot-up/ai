package course.structuredanswers;

import com.fasterxml.jackson.annotation.JsonProperty;
import dev.langchain4j.model.output.structured.Description;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import java.time.format.DateTimeParseException;
import java.util.List;
import java.util.Locale;

/** What the model has to fill in. It is simpler than the real invoice, and every field that must not be missing says so. */
public record InvoiceForm(
        @JsonProperty(required = true) @Description("the shop that sends the invoice") String seller,
        @JsonProperty(required = true) @Description("the date exactly as it is written in the mail, or the word none") String date,
        @JsonProperty(required = true) List<Line> items,
        @JsonProperty(required = true) @Description("what has to be paid in the end") BigDecimal total) {

    /** One line of the form. */
    public record Line(
            @JsonProperty(required = true) String name,
            @JsonProperty(required = true) int count,
            @JsonProperty(required = true) @Description("the price of one piece") BigDecimal price) {
    }

    private static final DateTimeFormatter WRITTEN = DateTimeFormatter.ofPattern("d MMMM yyyy", Locale.ENGLISH);

    /** The real invoice. The model only copies the date, and Java understands it. A date that cannot be read is no date. */
    public Invoice toInvoice() {
        LocalDate day;
        try {
            day = LocalDate.parse(date, WRITTEN);
        } catch (DateTimeParseException e) {
            day = null;
        }
        return new Invoice(seller, day, items.stream().map(i -> new Invoice.Item(i.name(), i.count(), i.price())).toList(), total);
    }
}
