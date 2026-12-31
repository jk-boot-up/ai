package course.betterretrieval;

import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/** The help pages of an invented tool shop, and real questions of customers with the page that answers them. */
final class Shelf {

    static final List<String> PAGES = List.of(
            "Drill BX-200: The battery is full after 45 minutes. The green light stays on.",
            "Drill BX-210: The battery is full after 90 minutes. The green light stays on.",
            "Drill BX-220: The battery is full after 60 minutes. The blue light stays on.",
            "Drill BX-230: The battery is full after 30 minutes. The blue light stays on.",
            "Saw KR-7: Change the blade when the cut becomes rough. Pull the plug first.",
            "Saw KR-8: Change the blade after 50 hours. Loosen the screw first.",
            "Error E17: The motor is too hot. Let the machine cool down for ten minutes.",
            "Error E18: The motor is blocked. Remove the wood and start again.",
            "Error E71: The battery is not inserted correctly. Push it in until it clicks.",
            "Error E81: The battery is too cold. Take it into a warm room.",
            "Returns: You can send back everything within 30 days, even if it has been used once.",
            "Repairs: Send the machine to our workshop. It is free during the first two years.",
            "Delivery: Parcels arrive within three days. Heavy machines take a week.",
            "Rental: You can borrow large machines for a day or a weekend.",
            "Safety: Always wear glasses and ear protection. Keep children away.",
            "Paint: One tin is enough for ten square metres. Let it dry overnight.");

    /** A question, and the beginning of the page that answers it. */
    static final Map<String, String> QUESTIONS = new LinkedHashMap<>();

    static {
        for (String page : PAGES) {                                      // the same question for every machine and every error
            String name = page.split(":")[0], number = name.substring(name.indexOf(' ') + 1);
            if (name.startsWith("Drill")) {
                QUESTIONS.put("How long does the " + number + " have to charge?", name);
            } else if (name.startsWith("Saw")) {
                QUESTIONS.put("When does the " + number + " need a new blade?", name);
            } else if (name.startsWith("Error")) {
                QUESTIONS.put("What does " + number + " mean?", name);
            }
        }
        QUESTIONS.put("I do not like it, can I get my money back?", "Returns");
        QUESTIONS.put("It is broken, who can fix it?", "Repairs");
        QUESTIONS.put("I only need a big machine once", "Rental");
        QUESTIONS.put("When will my order be here?", "Delivery");
        QUESTIONS.put("How do I protect my eyes?", "Safety");
        QUESTIONS.put("How much do I need for a wall of twenty square metres?", "Paint");
    }

    /** The name of a page is what stands before the colon. */
    static String name(int page) {
        return PAGES.get(page).split(":")[0];
    }

    private Shelf() {
    }
}
