package course.structuredanswers;

import dev.langchain4j.service.SystemMessage;

/** Returns records instead of text. LangChain4j makes a form out of the record, and the record out of the answer. */
public interface Bookkeeper {

    @SystemMessage("Read the invoice out of the mail.")
    InvoiceForm read(String mail);

    @SystemMessage("""
            What is the mood of this mail?
            ANGRY: the writer complains or has lost patience.
            NEUTRAL: a plain request or a fact.
            FRIENDLY: the writer thanks or praises.""")
    Mood mood(String mail);

    /** One of a few fixed answers. */
    enum Mood {
        FRIENDLY, NEUTRAL, ANGRY
    }
}
