package course.answersfromdocuments;

import java.util.List;

/** The staff handbook of an invented company. */
final class Handbook {

    /** One page of it. */
    record Page(int number, String title, String text) {
    }

    static final List<Page> PAGES = List.of(
            new Page(3, "Holidays", "Everybody has 27 days of holiday a year. In the first year, it is 25. Days that are left over can be used until the end of March."),
            new Page(5, "Illness", "If you are ill, call the office before nine o'clock. A note from the doctor is needed from the third day on."),
            new Page(8, "Working at home", "You can work at home on two days a week. Tell your team one day before. Wednesday is the day when everybody is in the office."),
            new Page(11, "Business trips", "Trains are booked in second class. For a hotel, up to 120 euros a night are paid. Hand in the receipts within 30 days."),
            new Page(14, "Laptop and phone", "A new laptop comes every four years. If something is lost, tell the help desk at once, on number 4455."),
            new Page(17, "Bicycles", "The company pays half of the price of a bicycle, up to 600 euros, once in three years."),
            new Page(20, "Dogs", "Dogs are welcome on the ground floor, if all colleagues in the room agree."));

    private Handbook() {
    }
}
