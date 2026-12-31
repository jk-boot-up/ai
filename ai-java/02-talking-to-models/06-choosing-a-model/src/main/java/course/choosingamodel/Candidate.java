package course.choosingamodel;

/** Somebody who applies for the job of sorting letters. */
public interface Candidate {

    /** The department, and how sure the candidate is, from 0 to 1. */
    record Choice(String department, double sure) {
    }

    Choice sort(String letter);
}
