package course.splittingdocuments;

import java.util.ArrayList;
import java.util.List;

/** Three ways to cut a long text into pieces. */
public final class Splitter {

    private Splitter() {
    }

    /** With the ruler: a new piece after every so many letters. */
    public static List<String> byLength(String text, int size) {
        var pieces = new ArrayList<String>();
        for (int from = 0; from < text.length(); from += size) {
            pieces.add(text.substring(from, Math.min(text.length(), from + size)));
        }
        return pieces;
    }

    /** Whole sentences, up to a certain length. The last sentences of a piece are repeated in the next one. */
    public static List<String> bySentences(String text, int size, int repeated) {
        var sentences = List.of(text.replaceAll("#[^\n]*\n", "").strip().split("(?<=[.!?])\\s+"));
        var pieces = new ArrayList<String>();
        var piece = new ArrayList<String>();
        for (String sentence : sentences) {
            if (!piece.isEmpty() && String.join(" ", piece).length() + sentence.length() > size) {
                pieces.add(String.join(" ", piece));
                piece = new ArrayList<>(piece.subList(Math.max(0, piece.size() - repeated), piece.size()));
            }
            piece.add(sentence);
        }
        pieces.add(String.join(" ", piece));
        return pieces;
    }

    /** One piece for each chapter, with its heading. A chapter that is too long is cut by sentences, and each part keeps the heading. */
    public static List<String> byHeadings(String text, int size) {
        var pieces = new ArrayList<String>();
        for (String chapter : text.strip().split("(?m)^# ")) {
            if (!chapter.isBlank()) {
                String[] parts = chapter.split("\n", 2);
                for (String piece : bySentences(parts[1], size, 0)) {
                    pieces.add(parts[0].strip() + ": " + piece);
                }
            }
        }
        return pieces;
    }
}
