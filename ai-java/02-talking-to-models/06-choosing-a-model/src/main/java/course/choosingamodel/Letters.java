package course.choosingamodel;

import java.util.List;

/** Letters to an online shop, sorted by a person. They are invented. */
final class Letters {

    /** A letter, and the department that it really belongs to. */
    record Letter(String text, String department) {
    }

    /** Solved examples, which every candidate may look at. */
    static final List<Letter> EXAMPLES = List.of(
            new Letter("Where is my order?", "delivery"),
            new Letter("The parcel has not arrived yet.", "delivery"),
            new Letter("The glass was broken when I opened the box.", "damage"),
            new Letter("It does not work any more, a part is missing.", "damage"),
            new Letter("Why does the invoice say 30 euros?", "bill"),
            new Letter("I want my money back.", "bill"),
            new Letter("Do you have this in green?", "question"),
            new Letter("What time do you close?", "question"));

    /** For the exam. No candidate has seen them. */
    static final List<Letter> TEST = List.of(
            new Letter("My parcel was supposed to come on Monday. It is Friday.", "delivery"),
            new Letter("The cup has a crack from top to bottom.", "damage"),
            new Letter("You took the money twice from my account.", "bill"),
            new Letter("Do you also sell the blue one in large?", "question"),
            new Letter("The driver left it in the rain, and now the book is a sponge.", "damage"),
            new Letter("According to your page it is at my door. My door knows nothing about it.", "delivery"),
            new Letter("Why do I pay for shipping if I collect it myself?", "bill"),
            new Letter("Is the lamp also suitable for a bathroom?", "question"),
            new Letter("One leg is shorter than the others, the table wobbles.", "damage"),
            new Letter("I moved. Please send it to the new address, it is still on its way.", "delivery"),
            new Letter("The discount is missing on the invoice.", "bill"),
            new Letter("Until when are you open on Saturday?", "question"));

    private Letters() {
    }
}
