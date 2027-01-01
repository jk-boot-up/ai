package course.agentmemory;

import com.fasterxml.jackson.annotation.JsonProperty;
import dev.langchain4j.model.chat.Capability;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.service.AiServices;
import dev.langchain4j.service.SystemMessage;
import dev.langchain4j.service.UserMessage;
import dev.langchain4j.service.V;
import java.io.IOException;
import java.util.List;
import java.util.Locale;
import java.util.TreeMap;
import java.util.stream.Collectors;

/** The waiter of a small café. It writes down what matters, and reads it before each answer. */
public class Waiter {

    /** The kinds of facts that we want to know. Everything else is not written down. */
    public enum Kind {
        NAME, ALLERGY, FAVOURITE_DRINK
    }

    /** A fact about the guest. */
    public record Fact(@JsonProperty(required = true) Kind kind, @JsonProperty(required = true) String value) {
    }

    /** What the model finds in a message. */
    public record Facts(@JsonProperty(required = true) List<Fact> facts) {
    }

    interface Listener {

        @SystemMessage("""
                Find facts that the guest says about themselves. NAME: what they are called. ALLERGY: what makes them ill.
                FAVOURITE_DRINK: what they like to drink now. A question contains no facts. If there are none, return an empty list.
                The value is only the decisive word from the message.""")
        Facts listen(String message);
    }

    interface Speaker {

        @SystemMessage("You are the waiter of a small café. Answer in one short sentence.\nOn the card for this guest: {{card}}\nYour notes about this guest: {{notes}}")
        @UserMessage("{{message}}")
        String answer(@V("card") String card, @V("notes") String notes, @V("message") String message);
    }

    private final Listener listener;
    private final Speaker speaker;
    private final Notebook notebook;

    /** The listener may think before it writes something down. The speaker answers at once. */
    public Waiter(ChatModel thinking, ChatModel quick, Notebook notebook) {
        this.listener = AiServices.create(Listener.class, thinking);
        this.speaker = AiServices.create(Speaker.class, quick);
        this.notebook = notebook;
    }

    /** Writes down what is new, but only what the guest has really said. */
    public boolean listen(String guest, String message) throws IOException {
        boolean news = false;
        for (Fact fact : listener.listen(message).facts()) {
            if (!said(message, fact.value())) {
                continue;
            }
            news = true;
            switch (fact.kind()) {
                case NAME -> notebook.note(guest, "name", fact.value());
                case FAVOURITE_DRINK -> notebook.note(guest, "favourite drink", fact.value());
                case ALLERGY -> notebook.add(guest, "allergy", fact.value());     // never replaced: a lost allergy would be dangerous
            }
        }
        return news;
    }

    static boolean said(String message, String value) {
        return value != null && !value.isBlank() && message.toLowerCase(Locale.ROOT).contains(value.toLowerCase(Locale.ROOT));
    }

    /** The model only sees the cakes that this guest may eat. So it cannot recommend a wrong one by mistake. */
    public String answer(String guest, String message) {
        var known = new TreeMap<>(notebook.about(guest));
        List<String> allergies = known.containsKey("allergy") ? List.of(known.get("allergy").split(", ")) : List.of();
        String notes = known.isEmpty() ? "none" : known.entrySet().stream().map(e -> e.getKey() + ": " + e.getValue()).collect(Collectors.joining(", "));
        return speaker.answer(String.join(", ", Card.safeFor(allergies)), notes, message).strip();
    }

    static Capability form() {
        return Capability.RESPONSE_FORMAT_JSON_SCHEMA;
    }
}
