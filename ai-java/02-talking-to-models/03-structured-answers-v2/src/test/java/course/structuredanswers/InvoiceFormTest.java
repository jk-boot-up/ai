package course.structuredanswers;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.util.List;
import org.junit.jupiter.api.Test;

/** From the form that the model fills in to the real invoice. */
class InvoiceFormTest {

    private static LocalDate date(String written) {
        return new InvoiceForm("Shop", written, List.of(), BigDecimal.ONE).toInvoice().date();
    }

    @Test
    void javaUnderstandsTheDate() {
        assertEquals(LocalDate.of(2026, 3, 12), date("12 March 2026"));
    }

    @Test
    void whatIsNoDateBecomesNoDate() {
        assertNull(date("none"));
        assertNull(date("Not specified"));
        assertNull(date("40 March 2026"));
    }
}
