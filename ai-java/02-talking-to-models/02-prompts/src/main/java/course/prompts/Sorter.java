package course.prompts;

import course.prompts.Letters.Letter;
import dev.langchain4j.data.message.SystemMessage;
import dev.langchain4j.data.message.UserMessage;
import dev.langchain4j.model.chat.ChatModel;
import java.util.List;
import java.util.Locale;

/** Sends letters to the right department, with instructions that can be exchanged and compared. */
public class Sorter {

    static final List<String> DEPARTMENTS = List.of("delivery", "damage", "bill", "question");

    private final ChatModel model;
    private final String instructions;

    public Sorter(ChatModel model, String instructions) {
        this.model = model;
        this.instructions = instructions;
    }

    /** What the model really writes. */
    public String raw(String letter) {
        return model.chat(SystemMessage.from(instructions), UserMessage.from(letter)).aiMessage().text().strip();
    }

    /** The department, or "unusable" if the program cannot do anything with the answer. */
    public String sort(String letter) {
        String said = raw(letter).toLowerCase(Locale.ROOT);
        List<String> named = DEPARTMENTS.stream().filter(said::contains).toList();
        return named.size() == 1 ? named.getFirst() : "unusable";      // "Answer: damaged." is fine, two departments at once are not
    }

    /** How many letters go to the right place, and how many answers are unusable. */
    public int[] test(List<Letter> letters) {
        int right = 0, unusable = 0;
        for (Letter letter : letters) {
            String department = sort(letter.text());
            right += department.equals(letter.department()) ? 1 : 0;
            unusable += department.equals("unusable") ? 1 : 0;
        }
        return new int[] {right, unusable};
    }
}
