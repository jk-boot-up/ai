package course.vectorindex;

import java.util.Random;

/** Invented places on a map of meanings, for a huge collection of holiday photos. Similar motifs form little clouds. */
final class Photos {

    static final int NUMBERS = 32;

    private Photos() {
    }

    /** Places around some hundred motifs, each with length one. */
    static float[][] make(int count, int motifs, long seed) {
        var random = new Random(seed);
        var centres = new float[motifs][];
        for (int m = 0; m < motifs; m++) {
            centres[m] = near(new float[NUMBERS], 1, random);
        }
        var photos = new float[count][];
        for (int i = 0; i < count; i++) {
            photos[i] = near(centres[random.nextInt(motifs)], 0.13f, random);
        }
        return photos;
    }

    /** A new place near another one. */
    static float[] near(float[] place, float distance, Random random) {
        var next = new float[NUMBERS];
        double length = 0;
        for (int i = 0; i < NUMBERS; i++) {
            next[i] = place[i] + distance * (float) random.nextGaussian();
            length += next[i] * next[i];
        }
        for (int i = 0; i < NUMBERS; i++) {
            next[i] /= (float) Math.sqrt(length);
        }
        return next;
    }
}
