package course.nextword;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Random;
import java.util.TreeMap;

/** A tiny language model: it counts which word followed which words, and nothing else. */
public class NextWord {

    static final String END = ".";

    private final int looksBack;
    private final Map<List<String>, Map<String, Integer>> counts = new HashMap<>();

    /** A model that looks back at this many words. */
    public NextWord(int looksBack) {
        this.looksBack = looksBack;
    }

    /** Reads sentences, and counts for every place in them which word comes next. */
    public void read(List<String> sentences) {
        for (String sentence : sentences) {
            List<String> words = start();
            for (String word : (sentence + " " + END).split(" ")) {
                counts.computeIfAbsent(end(words), k -> new TreeMap<>()).merge(word, 1, Integer::sum);
                words.add(word);
            }
        }
    }

    /** The chance of each word that can come next, the most likely first. Empty if it has never seen these words. */
    public List<Map.Entry<String, Double>> next(List<String> words) {
        List<String> all = start();
        all.addAll(words);
        Map<String, Integer> seen = counts.getOrDefault(end(all), Map.of());
        double total = seen.values().stream().mapToInt(Integer::intValue).sum();
        return seen.entrySet().stream()
                .map(e -> Map.entry(e.getKey(), e.getValue() / total))
                .sorted(Comparator.comparing((Map.Entry<String, Double> e) -> -e.getValue()).thenComparing(Map.Entry::getKey))
                .toList();
    }

    /** Writes a sentence word by word. Warmth 0 always takes the most likely word; the warmer, the more daring. */
    public String write(double warmth, Random random) {
        List<String> words = new ArrayList<>();
        while (words.size() < 30) {
            String word = choose(next(words), warmth, random);
            if (word.equals(END)) {
                break;
            }
            words.add(word);
        }
        return String.join(" ", words);
    }

    static String choose(List<Map.Entry<String, Double>> choices, double warmth, Random random) {
        if (warmth == 0) {
            return choices.getFirst().getKey();
        }
        double[] share = choices.stream().mapToDouble(c -> Math.pow(c.getValue(), 1 / warmth)).toArray();
        double ball = random.nextDouble() * Arrays.stream(share).sum();
        for (int i = 0; i < share.length; i++) {
            ball -= share[i];
            if (ball < 0) {
                return choices.get(i).getKey();
            }
        }
        return choices.getLast().getKey();
    }

    /** In how many places of new sentences the model has any idea at all, and in how many its first guess is right. */
    public double[] test(List<String> sentences) {
        int places = 0, knows = 0, right = 0;
        for (String sentence : sentences) {
            List<String> words = new ArrayList<>();
            for (String word : (sentence + " " + END).split(" ")) {
                var choices = next(words);
                places++;
                knows += choices.isEmpty() ? 0 : 1;
                right += !choices.isEmpty() && choices.getFirst().getKey().equals(word) ? 1 : 0;
                words.add(word);
            }
        }
        return new double[] {(double) knows / places, (double) right / places};
    }

    public int size() {
        return counts.values().stream().mapToInt(Map::size).sum();
    }

    private List<String> start() {
        return new ArrayList<>(Collections.nCopies(looksBack, ""));
    }

    private List<String> end(List<String> words) {
        return List.copyOf(words.subList(words.size() - looksBack, words.size()));
    }
}
