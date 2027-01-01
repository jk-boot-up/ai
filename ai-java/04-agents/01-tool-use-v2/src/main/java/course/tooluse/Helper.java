package course.tooluse;

import dev.langchain4j.service.SystemMessage;

/** The helper of the garden shop. */
public interface Helper {

    @SystemMessage("You help in a garden shop. Use the tools for everything about stock and prices. Answer in one short sentence.")
    String ask(String question);
}
