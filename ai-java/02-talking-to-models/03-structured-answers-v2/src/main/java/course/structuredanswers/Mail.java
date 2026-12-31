package course.structuredanswers;

/** Three mails with invoices, as people write them. They are invented. */
final class Mail {

    static final String GOOD = """
            Hello! Thank you for your order of 12 March 2026. You get 3 wooden chairs for 45.50 each
            and 1 table for 210.00. Please pay 346.50 to us, the Oak Workshop.""";

    static final String WRONG_SUM = """
            Bakery Sun, 2 April 2026. 20 rolls at 0.60, 4 loaves of bread at 3.20. Together 28.40, thank you!""";

    static final String NO_DATE = """
            Hi, it's the garden shop Green Thumb. 5 bags of soil, 7.90 each, that makes 39.50. See you soon!""";

    private Mail() {
    }
}
