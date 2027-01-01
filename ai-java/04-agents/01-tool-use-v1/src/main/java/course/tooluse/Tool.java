package course.tooluse;

import com.fasterxml.jackson.databind.JsonNode;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import java.util.function.Function;

/** A method that the model may ask for: its name, what it does, its parameters with their kinds, and the Java code behind it. */
public record Tool(String name, String description, Map<String, Parameter> parameters, Function<JsonNode, String> code) {

    /** What goes into a parameter: a whole number, or a text from a fixed list. */
    public record Parameter(String kind, List<String> choices) {

        static Parameter number() {
            return new Parameter("integer", List.of());
        }

        static Parameter oneOf(List<String> choices) {
            return new Parameter("string", choices);
        }

        Map<String, Object> form() {
            return choices.isEmpty() ? Map.of("type", kind) : Map.of("type", kind, "enum", choices);
        }

        boolean fits(JsonNode value) {
            return value != null && (kind.equals("integer") ? value.isIntegralNumber() && value.canConvertToInt() : value.isTextual() && choices.contains(value.asText()));
        }
    }

    /** The description that the model gets to read. */
    Map<String, Object> form() {
        var fields = new TreeMap<String, Object>();
        parameters.forEach((parameter, kind) -> fields.put(parameter, kind.form()));
        return Map.of("type", "function", "function", Map.of("name", name, "description", description,
                "parameters", Map.of("type", "object", "properties", fields, "required", parameters.keySet().stream().sorted().toList())));
    }

    /** Calls the method, but only if everything is there and of the right kind. */
    String call(JsonNode arguments) {
        for (var p : parameters.entrySet()) {
            if (!p.getValue().fits(arguments.get(p.getKey()))) {
                return "error: " + p.getKey() + " is missing, or it is not possible";
            }
        }
        return code.apply(arguments);
    }
}
