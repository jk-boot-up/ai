package course.toolprotocol;

import java.util.List;
import java.util.Locale;
import java.util.stream.Collectors;

/** The catalogue of a town library. */
final class Catalogue {

    /** A book, and whether somebody has borrowed it. */
    record Book(String title, String author, boolean borrowed) {
    }

    private static final List<Book> BOOKS = List.of(
            new Book("The Whale at Night", "R. Olsen", false), new Book("Whales and Men", "T. Brandt", true),
            new Book("Bread from the Village", "A. Keller", false), new Book("The Last Lighthouse", "M. Duval", false));

    private Catalogue() {
    }

    static String find(String word) {
        String found = BOOKS.stream().filter(b -> (b.title() + " " + b.author()).toLowerCase(Locale.ROOT).contains(word.toLowerCase(Locale.ROOT)))
                .map(b -> b.title() + " by " + b.author() + (b.borrowed() ? ", borrowed" : ", on the shelf")).collect(Collectors.joining("; "));
        return found.isEmpty() ? "no book found" : found;
    }
}
