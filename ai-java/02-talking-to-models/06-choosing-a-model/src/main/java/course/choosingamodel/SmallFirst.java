package course.choosingamodel;

/** The cheap candidate answers. Only when it is unsure, the expensive one is asked. */
public class SmallFirst implements Candidate {

    private final Candidate small;
    private final Candidate large;
    private final double sureEnough;
    private int passedOn;

    public SmallFirst(Candidate small, Candidate large, double sureEnough) {
        this.small = small;
        this.large = large;
        this.sureEnough = sureEnough;
    }

    @Override
    public Choice sort(String letter) {
        Choice choice = small.sort(letter);
        if (choice.sure() >= sureEnough) {
            return choice;
        }
        passedOn++;
        return large.sort(letter);
    }

    public int passedOn() {
        return passedOn;
    }
}
