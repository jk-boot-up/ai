package course.savingcalls;

import java.util.LinkedHashMap;
import java.util.Locale;
import java.util.Map;

/** Remembers the answers to the last questions, and only asks when a question is new. */
public class SameQuestion implements Answers {

    private final Answers behind;
    private final Map<String, String> known;
    private int saved;

    /** Keeps at most {@code size} answers. Whatever was not needed for the longest time has to go. */
    public SameQuestion(Answers behind, int size) {
        this.behind = behind;
        this.known = new LinkedHashMap<>(16, 0.75f, true) {
            private static final long serialVersionUID = 1L;

            @Override
            protected boolean removeEldestEntry(Map.Entry<String, String> eldest) {
                return size() > size;
            }
        };
    }

    @Override
    public synchronized String to(String question) {
        String key = plain(question);
        String answer = known.get(key);
        if (answer != null) {
            saved++;
            return answer;
        }
        answer = behind.to(question);
        known.put(key, answer);
        return answer;
    }

    /** Capital letters, punctuation and extra spaces make no difference. */
    static String plain(String question) {
        return question.toLowerCase(Locale.ROOT).replaceAll("[^\\p{L}\\p{N}]+", " ").strip();
    }

    public int saved() {
        return saved;
    }
}
