package course.answersfromdocuments;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import course.tape.Tape;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.Test;
import org.springframework.ai.chat.client.ChatClient;

/** The assistant of Spring AI, with the recorded answers of the real models. */
class LibraryTest {

    private final Tape tape = Tape.open();
    private final ChatClient assistant = Library.careful(tape.url(), Library.store(tape.url(), Handbook.PAGES));

    @AfterEach
    void close() {
        tape.close();
    }

    @Test
    void answersAndNamesThePage() {
        var answer = Library.ask(assistant, "How many days of holiday do I get?", false);
        assertTrue(answer.text().contains("27"));
        assertEquals(3, answer.pages().getFirst());
    }

    @Test
    void aManagerSeesThePage() {
        assertTrue(Library.ask(assistant, Demo.SECRET, true).pages().contains(31));
    }

    @Test
    void nobodyElseDoes() {
        var answer = Library.ask(assistant, Demo.SECRET, false);
        assertFalse(answer.pages().contains(31));
        assertFalse(answer.text().contains("3 percent"));
    }
}
