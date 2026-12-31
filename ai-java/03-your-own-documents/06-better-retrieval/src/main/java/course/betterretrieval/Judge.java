package course.betterretrieval;

import dev.langchain4j.data.message.SystemMessage;
import dev.langchain4j.data.message.UserMessage;
import dev.langchain4j.model.chat.ChatModel;
import java.util.ArrayList;
import java.util.List;
import java.util.stream.Collectors;

/** Takes the best few pages of a fast search, and lets a language model choose between them. */
public class Judge implements Finder {

    private final Finder fast;
    private final ChatModel model;
    private final List<String> pages;
    private final int few;

    public Judge(Finder fast, ChatModel model, List<String> pages, int few) {
        this.fast = fast;
        this.model = model;
        this.pages = pages;
        this.few = few;
    }

    /** The chosen page moves to the front. Everything else stays in the order of the fast search. */
    @Override
    public List<Integer> find(String question, int count) {
        List<Integer> found = fast.find(question, Math.max(few, count));
        List<Integer> best = found.stream().limit(few).toList();
        String list = best.stream().map(pages::get).collect(Collectors.joining("\n"));
        String said = model.chat(SystemMessage.from("Which of these pages answers the question of the customer? Write only the name of the page, which stands before the colon.\n\n" + list),
                UserMessage.from(question)).aiMessage().text().strip();
        List<Integer> named = best.stream().filter(p -> said.startsWith(Shelf.name(p))).toList();
        if (named.isEmpty()) {
            return found.stream().limit(count).toList();                  // no usable answer: keep the order
        }
        var order = new ArrayList<>(found);
        order.remove(named.getFirst());
        order.addFirst(named.getFirst());
        return order.stream().limit(count).toList();
    }
}
