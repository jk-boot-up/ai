package course.agentloop;

import com.fasterxml.jackson.databind.JsonNode;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.function.BooleanSupplier;
import java.util.function.Consumer;
import java.util.function.UnaryOperator;

/** The loop: think, act, look at the result, and again. Until the work is really done, or until it has to be stopped. */
public class Agent {

    /** Decides about the next step: a language model, or a pretended one in a test. */
    @FunctionalInterface
    public interface Mind {

        /** Reads the whole conversation so far, and answers with wishes for tools, or with a text. */
        JsonNode next(List<Object> conversation) throws Exception;
    }

    private final Mind mind;
    private final Map<String, UnaryOperator<String>> tools;
    private final BooleanSupplier reached;
    private final int most;
    private final Consumer<String> log;

    /** The work is only done when {@code reached} says so. After {@code most} steps, it is stopped. */
    public Agent(Mind mind, Map<String, UnaryOperator<String>> tools, BooleanSupplier reached, int most, Consumer<String> log) {
        this.mind = mind;
        this.tools = tools;
        this.reached = reached;
        this.most = most;
        this.log = log;
    }

    public String work(String rules, String task) throws Exception {
        var conversation = new ArrayList<Object>(List.of(Map.of("role", "system", "content", rules), Map.of("role", "user", "content", task)));
        for (int step = 0; step < most; step++) {
            JsonNode message = mind.next(conversation);
            conversation.add(message);
            if (!message.path("tool_calls").isEmpty()) {
                for (JsonNode wish : message.get("tool_calls")) {
                    conversation.add(act(wish.at("/function/name").asText(), wish.at("/function/arguments")));
                }
            } else if (reached.getAsBoolean()) {                                // the program checks it, and does not just believe it
                return message.path("content").asText().strip();
            } else {
                log.accept("says: " + message.path("content").asText().strip().replaceAll("\\s+", " "));
                log.accept("  -> not finished yet");
                conversation.add(Map.of("role", "user", "content", "This is not finished: no lamp was sent yet. Go on with the tools."));
            }
        }
        return "stopped after " + most + " steps, a person has to take over";
    }

    private Map<String, Object> act(String name, JsonNode arguments) {
        String input = arguments.isEmpty() ? "" : arguments.elements().next().asText();
        var tool = tools.get(name);
        String result = tool == null ? "error: there is no tool " + name : tool.apply(input);
        log.accept(name + " (" + input + ")");
        log.accept("  -> " + result);
        return Map.of("role", "tool", "tool_name", name, "content", result);
    }
}
