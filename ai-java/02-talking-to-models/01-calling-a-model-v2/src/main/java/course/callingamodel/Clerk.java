package course.callingamodel;

import dev.langchain4j.service.MemoryId;
import dev.langchain4j.service.SystemMessage;
import dev.langchain4j.service.UserMessage;

/** The helper of the bookshop, as the rest of the program sees it. Nobody writes the class for it: LangChain4j does. */
public interface Clerk {

    @SystemMessage("You are the helper of a small bookshop. Answer in one short sentence.")
    String answer(@MemoryId String customer, @UserMessage String question);
}
