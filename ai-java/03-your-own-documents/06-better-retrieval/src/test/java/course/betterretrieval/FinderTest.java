package course.betterretrieval;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import dev.langchain4j.data.message.AiMessage;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.chat.request.ChatRequest;
import dev.langchain4j.model.chat.response.ChatResponse;
import java.io.IOException;
import java.util.List;
import org.junit.jupiter.api.Test;

/** Searching for words, joining, and judging. */
class FinderTest {

    private static Finder always(Integer... pages) {
        return (question, count) -> List.of(pages).stream().limit(count).toList();
    }

    private static ChatModel says(String answer) {
        return new ChatModel() {
            @Override
            public ChatResponse chat(ChatRequest request) {
                return ChatResponse.builder().aiMessage(AiMessage.from(answer)).build();
            }
        };
    }

    @Test
    void exactNumbersAreFound() throws IOException {
        var words = new WordFinder(Shelf.PAGES);
        assertEquals("Drill BX-210", Shelf.name(words.find("bx-210?", 1).getFirst()));
        assertEquals("Error E71", Shelf.name(words.find("What does E71 mean?", 1).getFirst()));
    }

    @Test
    void onlySmallWordsFindNothing() throws IOException {
        assertEquals(List.of(), new WordFinder(Shelf.PAGES).find("What is it?", 3));
    }

    @Test
    void whatBothFindWins() {
        assertEquals(List.of(2, 1, 3), new BothFinder(always(1, 2), always(3, 2)).find("x", 3));
    }

    @Test
    void theJudgeMovesOnePageToTheFront() {
        var judge = new Judge(always(0, 1, 2, 3), says("Drill BX-220"), Shelf.PAGES, 3);
        assertEquals(List.of(2, 0, 1, 3), judge.find("x", 4));
    }

    @Test
    void anUnusableJudgementChangesNothing() {
        assertEquals(List.of(0, 1), new Judge(always(0, 1, 2), says("Hard to say."), Shelf.PAGES, 3).find("x", 2));
        assertEquals(List.of(0, 1), new Judge(always(0, 1, 2), says("Paint"), Shelf.PAGES, 3).find("x", 2), "not among the candidates");
    }

    @Test
    void everyQuestionHasItsPage() {
        assertEquals(16, Shelf.QUESTIONS.size());
        assertTrue(Shelf.QUESTIONS.values().stream().allMatch(name -> Shelf.PAGES.stream().anyMatch(p -> p.startsWith(name + ":"))));
    }
}
