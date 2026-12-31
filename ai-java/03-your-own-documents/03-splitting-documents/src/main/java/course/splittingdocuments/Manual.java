package course.splittingdocuments;

import java.util.List;

/** The manual of a coffee machine, and questions about it. Everything is invented. */
final class Manual {

    static final String TEXT = """
            # First use
            Take the machine out of the box and put it on a flat, dry table. Fill the tank with fresh cold water. Run it twice without coffee, so that the pipes are clean.

            # Making coffee
            Put ground coffee into the filter, seven grams for one cup. Press the round button once for a small cup, and twice for a large one. The light blinks while the water is heating up. When the light is steady, the coffee runs.

            # Milk foam
            Turn the steam knob to the left. Hold the pipe just below the surface of the milk. After thirty seconds, the foam is thick enough. Wipe the pipe at once, because dried milk is hard to remove.

            # Removing lime
            Hard water leaves lime in the pipes. The red light tells you when it is time. Mix one bag of powder with half a litre of water and pour it into the tank. Hold both buttons for five seconds. Never use vinegar, because it damages the seals.

            # When something is wrong
            If no water comes out, the tank is not in its place. Take it out and push it in again until it clicks. If the coffee is too thin, use finer powder. If the machine leaks, pull the plug and call the service.

            # Guarantee
            The guarantee lasts for three years. Keep the bill. It does not cover damage from vinegar or from a fall.
            """;

    /** A question, and the words that a piece must contain to answer it completely. */
    record Question(String text, List<String> needed) {
    }

    static final List<Question> QUESTIONS = List.of(
            new Question("How do I get a large cup of coffee?", List.of("round button", "twice for a large")),
            new Question("How do I start removing the lime?", List.of("bag of powder", "both buttons for five seconds")),
            new Question("No water comes out, what should I do?", List.of("tank is not in its place", "until it clicks")),
            new Question("How long do I hold the pipe into the milk for foam?", List.of("steam knob", "thirty seconds")),
            new Question("Does the guarantee cover damage from vinegar?", List.of("guarantee", "does not cover damage from vinegar")),
            new Question("What do I do before the first coffee?", List.of("fresh cold water", "twice without coffee")));

    private Manual() {
    }
}
