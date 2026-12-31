package course.embeddingsinsidejava;

import static org.junit.jupiter.api.Assertions.assertEquals;

import java.io.ByteArrayOutputStream;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import org.junit.jupiter.api.Test;

/** The demo has to print exactly what the documents and the animation quote. */
class DemoTest {

    @Test
    void theDemoPrintsWhatTheDocumentsQuote() throws Exception {
        PrintStream before = System.out;
        var printed = new ByteArrayOutputStream();
        try (var out = new PrintStream(printed, true, StandardCharsets.UTF_8)) {
            System.setOut(out);
            Demo.main(new String[0]);
        } finally {
            System.setOut(before);
        }
        String text = printed.toString(StandardCharsets.UTF_8).replace(System.lineSeparator(), "\n").stripTrailing();
        assertEquals(Files.readString(Path.of("expected-output.txt")).stripTrailing(), text);
    }
}
