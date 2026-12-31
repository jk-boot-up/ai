package course.structuredanswers;

import static org.junit.jupiter.api.Assertions.assertEquals;

import course.structuredanswers.Invoice.Item;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.util.List;
import org.junit.jupiter.api.Test;

/** The checks that Java does by itself, without any model. */
class InvoiceTest {

    private static final String TEXT = "On 5 May 2026: 2 pens at 1.10, together 2.20";

    private static Invoice invoice(LocalDate date, String price, String total) {
        return new Invoice("Shop", date, List.of(new Item("pen", 2, new BigDecimal(price))), new BigDecimal(total));
    }

    @Test
    void aGoodInvoiceHasNoProblems() {
        assertEquals(List.of(), invoice(LocalDate.of(2026, 5, 5), "1.10", "2.20").problems(TEXT));
    }

    @Test
    void noticesAWrongSum() {
        assertEquals(List.of("the items make 2.20, but the total says 3.20"), invoice(LocalDate.of(2026, 5, 5), "1.10", "3.20").problems(TEXT));
    }

    @Test
    void noticesInventions() {
        assertEquals(List.of("the year 2024 is not in the text"), invoice(LocalDate.of(2024, 1, 31), "1.10", "2.20").problems(TEXT));
        assertEquals(List.of("the price 1.15 is not in the text"), invoice(LocalDate.of(2026, 5, 5), "1.15", "2.30").problems(TEXT));
    }

    @Test
    void noticesAMissingDate() {
        assertEquals(List.of("the date is missing"), invoice(null, "1.10", "2.20").problems(TEXT));
    }

    @Test
    void moneyIsExact() {
        assertEquals(new BigDecimal("0.30"), new Item("sweet", 3, new BigDecimal("0.10")).sum());
    }
}
