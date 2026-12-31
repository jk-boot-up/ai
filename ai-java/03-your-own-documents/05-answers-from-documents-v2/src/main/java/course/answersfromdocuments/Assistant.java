package course.answersfromdocuments;

import dev.langchain4j.service.Result;
import dev.langchain4j.service.SystemMessage;

/** The assistant for the staff. The result also carries the pages that were read. */
public interface Assistant {

    @SystemMessage("""
            You answer questions of the staff. Use only the pages in the message, and answer in one short sentence.
            If the answer is not on these pages, write exactly: The handbook says nothing about that.""")
    Result<String> ask(String question);
}
