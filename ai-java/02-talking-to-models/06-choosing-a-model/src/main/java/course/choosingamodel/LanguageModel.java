package course.choosingamodel;

import dev.langchain4j.data.message.SystemMessage;
import dev.langchain4j.data.message.UserMessage;
import dev.langchain4j.model.chat.ChatModel;
import java.util.List;
import java.util.Locale;
import java.util.stream.Collectors;

/** A language model gets the task and the solved examples as a prompt. */
public class LanguageModel implements Candidate {

    private static final List<String> DEPARTMENTS = List.of("delivery", "damage", "bill", "question");

    private final ChatModel model;
    private final String task;

    public LanguageModel(ChatModel model, List<Letters.Letter> examples) {
        this.model = model;
        this.task = "You sort letters to an online shop. Answer with exactly one word: delivery, damage, bill or question.\n\n"
                + examples.stream().map(e -> "Letter: " + e.text() + " Answer: " + e.department()).collect(Collectors.joining("\n"));
    }

    @Override
    public Choice sort(String letter) {
        String said = model.chat(SystemMessage.from(task), UserMessage.from(letter)).aiMessage().text().toLowerCase(Locale.ROOT);
        List<String> named = DEPARTMENTS.stream().filter(said::contains).toList();
        return named.size() == 1 ? new Choice(named.getFirst(), 1) : new Choice("unusable", 0);
    }
}
