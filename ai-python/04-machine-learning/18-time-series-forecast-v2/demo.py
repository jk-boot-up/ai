"""Follows the ice cream seller for three years, and catches a forecast that looks into the future."""

from sales import columns, exam, ice_cream, last_week, line, trees


def main() -> None:
    data = ice_cream()
    print("Three years of ice cream")
    months = data["sold"].groupby(data.index.month).mean()
    for month, name in ((1, "January"), (4, "April"), (7, "July"), (10, "October")):
        print(f"  {name:<8} {months[month]:.0f} a day")

    table = columns(data)
    print("\nThe past becomes columns")
    row = table.iloc[500]
    print(f"  for {table.index[500]:%A} in week {table.index[500].isocalendar().week}: a week before {row['week_before']:.0f}, average week {row['average_week']:.0f}, average month {row['average_month']:.0f}; sold {row['sold']:.0f}")
    print(f"  {len(table)} rows, {table.shape[1] - 1} columns, all known seven days before")

    print("\nThree forecasts for next week")
    print(f"  like last week     wrong by {last_week(table):.1f}")
    print(f"  a straight line    wrong by {exam(line(), table):.1f}")
    print(f"  boosted trees      wrong by {exam(trees(), table):.1f}")

    print("\nThe same exam, but shuffled")
    print(f"  boosted trees      wrong by {exam(trees(), table, honest=False):.1f}: too good to be true")

    print("\nHow far ahead")
    for ahead in (1, 3, 7, 28):
        print(f"  {ahead:>2} {'day ' if ahead == 1 else 'days'} ahead: wrong by {exam(line(), columns(data, ahead)):.1f}")

    print("\nA column from the future")
    cheat = table.assign(heat=data["heat"])
    print(f"  with the heat of the day itself: wrong by {exam(line(), cheat):.1f}, but nobody knows it a week before")


if __name__ == "__main__":
    main()
