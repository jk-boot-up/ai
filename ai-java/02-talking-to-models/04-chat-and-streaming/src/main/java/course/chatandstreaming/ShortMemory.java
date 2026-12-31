package course.chatandstreaming;

import dev.langchain4j.data.message.ChatMessage;
import dev.langchain4j.data.message.SystemMessage;
import dev.langchain4j.data.message.UserMessage;
import java.util.ArrayList;
import java.util.List;
import java.util.function.UnaryOperator;

/** Keeps the last messages word for word, and everything older only as a short note. */
public class ShortMemory {

    private final String rules;
    private final int keep;
    private final UnaryOperator<String> summarise;
    private final List<ChatMessage> recent = new ArrayList<>();
    private String note = "";

    /** The last {@code keep} messages stay as they are. The function turns a long text into a short note. */
    public ShortMemory(String rules, int keep, UnaryOperator<String> summarise) {
        this.rules = rules;
        this.keep = keep;
        this.summarise = summarise;
    }

    public void add(ChatMessage message) {
        recent.add(message);
        if (recent.size() > keep + 1) {                                   // always a question together with its answer
            var old = new ArrayList<>(recent.subList(0, 2));
            recent.subList(0, 2).clear();
            String said = old.getFirst() instanceof UserMessage user ? user.singleText() : "";      // only the customer's own words
            note = summarise.apply((note.isEmpty() ? "" : "Known so far: " + note + "\n") + "The customer says: " + said);
        }
    }

    /** What is sent to the model: the rules, the note, and the last messages. */
    public List<ChatMessage> messages() {
        var all = new ArrayList<ChatMessage>();
        all.add(SystemMessage.from(note.isEmpty() ? rules : rules + "\nWhat you know about the customer: " + note));
        all.addAll(recent);
        return all;
    }

    public String note() {
        return note;
    }
}
