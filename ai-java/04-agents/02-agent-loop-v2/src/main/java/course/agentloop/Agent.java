package course.agentloop;

import dev.langchain4j.memory.chat.MessageWindowChatMemory;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.service.AiServices;
import dev.langchain4j.service.SystemMessage;
import java.util.function.BooleanSupplier;
import java.util.function.Consumer;

/** LangChain4j runs the loop over the tools. Whether the work is really done is still checked by us. */
public class Agent {

    /** What the library fills with life. */
    interface Worker {

        @SystemMessage("You repair orders in a lamp shop, with the tools. First find out what happened, then make sure that the customer gets a lamp. "
                + "Never stop before a lamp was sent. At the end, write one short sentence to the customer.")
        String work(String task);
    }

    private final Worker worker;
    private final BooleanSupplier reached;
    private final Consumer<String> log;

    /** At most {@code most} rounds over the tools, each time the worker is asked. */
    public Agent(ChatModel model, Object tools, BooleanSupplier reached, int most, Consumer<String> log) {
        this.worker = AiServices.builder(Worker.class).chatModel(model).tools(tools).chatMemory(MessageWindowChatMemory.withMaxMessages(40)).maxToolCallingRoundTrips(most).build();
        this.reached = reached;
        this.log = log;
    }

    /** Sends the worker back to work if it only claims to be done, but not for ever. */
    public String work(String task, int attempts) {
        String next = task;
        for (int i = 0; i < attempts; i++) {
            String said;
            try {
                said = worker.work(next);
            } catch (RuntimeException e) {
                if (!String.valueOf(e.getMessage()).contains("maxToolCallingRoundTrips")) {
                    throw e;                                                // something else is broken, and must not be hidden
                }
                return "stopped, too many steps: a person has to take over";
            }
            if (reached.getAsBoolean()) {
                return said == null ? "" : said.strip();
            }
            log.accept("says: " + (said == null ? "nothing" : said.strip().replaceAll("\\s+", " ")));
            log.accept("  -> not finished yet");
            next = "This is not finished: no lamp was sent yet. Go on with the tools.";
        }
        return "stopped after " + attempts + " attempts: a person has to take over";
    }
}
