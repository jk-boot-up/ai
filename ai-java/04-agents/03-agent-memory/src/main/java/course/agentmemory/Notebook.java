package course.agentmemory;

import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.ObjectMapper;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

/** What is known about each guest, in a file. It is still there when the program starts again tomorrow. */
public class Notebook {

    private static final ObjectMapper JSON = new ObjectMapper();

    private final Path file;
    private final Map<String, Map<String, String>> guests;

    public Notebook(Path file) throws IOException {
        this.file = file;
        this.guests = Files.exists(file) ? JSON.readValue(file.toFile(), new TypeReference<TreeMap<String, Map<String, String>>>() { }) : new TreeMap<>();
    }

    /** One fact of each kind. A new one replaces the old one, so that no two of them can contradict each other. */
    public void note(String guest, String kind, String value) throws IOException {
        guests.computeIfAbsent(guest, g -> new TreeMap<>()).put(kind, value);
        save();
    }

    /** For facts that must never get lost: a new one joins the old ones. */
    public void add(String guest, String kind, String value) throws IOException {
        String old = about(guest).getOrDefault(kind, "");
        if (!List.of(old.split(", ")).contains(value)) {
            note(guest, kind, old.isEmpty() ? value : old + ", " + value);
        }
    }

    public Map<String, String> about(String guest) {
        return Map.copyOf(guests.getOrDefault(guest, Map.of()));
    }

    /** Everything about this guest is gone, in the file as well. */
    public void forget(String guest) throws IOException {
        guests.remove(guest);
        save();
    }

    private void save() throws IOException {
        Path fresh = file.resolveSibling(file.getFileName() + ".new");           // first write it completely, and then exchange it
        JSON.writerWithDefaultPrettyPrinter().writeValue(fresh.toFile(), guests);
        Files.move(fresh, file, java.nio.file.StandardCopyOption.REPLACE_EXISTING);
    }
}
