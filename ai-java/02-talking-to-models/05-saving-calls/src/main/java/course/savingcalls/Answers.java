package course.savingcalls;

/** Somebody who answers questions: a model, or a memory in front of it. */
@FunctionalInterface
public interface Answers {

    String to(String question);
}
