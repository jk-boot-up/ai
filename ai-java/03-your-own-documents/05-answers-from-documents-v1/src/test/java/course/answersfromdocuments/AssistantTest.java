package course.answersfromdocuments;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import course.tape.Tape;
import java.util.List;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.Test;

/** Looking up and answering, with the recorded answers of the real models. */
class AssistantTest {

    private final Tape tape = Tape.open();
    private final Ollama models = new Ollama(tape.url());

    @AfterEach
    void close() {
        models.close();
        tape.close();
    }

    @Test
    void findsThePageWithoutTheWord() throws Exception {
        var near = new Assistant(models, Handbook.PAGES, 0.2).lookUp("I feel terrible today. What do I have to do?", 2);
        assertEquals("Illness", near.getFirst().page().title());
    }

    @Test
    void answersFromThePage() throws Exception {
        var answer = new Assistant(models, Handbook.PAGES, 0.2).ask("How much may a hotel cost?");
        assertTrue(answer.text().contains("120"));
        assertEquals(11, answer.pages().getFirst().number());
    }

    @Test
    void admitsThatItDoesNotKnow() throws Exception {
        assertEquals(Assistant.NOTHING, new Assistant(models, Handbook.PAGES, 0.2).ask("Does the company pay for my gym?").text());
    }

    @Test
    void doesNotEvenAskTheModelWhenNoPageFits() throws Exception {
        var answer = new Assistant(models, Handbook.PAGES, 0.99).ask("Can I bring my dog?");
        assertEquals(new Assistant.Answer(Assistant.NOTHING, List.of()), answer);
    }

    @Test
    void thePagesAreInThePrompt() {
        assertTrue(Assistant.prompt(List.of(Handbook.PAGES.getLast())).endsWith("Page 20, Dogs: Dogs are welcome on the ground floor, if all colleagues in the room agree."));
    }
}
