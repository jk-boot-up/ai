"""Follows a whole year of weather records from a file to one small table with an answer for each month."""

import warnings

from weather import by_month, clean, read, troubles, year_as_text


def main() -> None:
    warnings.simplefilter("error")
    text = year_as_text()
    raw = read(text)
    print("A file becomes a table")
    print(f"  the first lines of the file: {text.splitlines()[:3]}")
    print(f"  the table: {raw.shape[0]} rows and {raw.shape[1]} columns")

    print("\nLooking before calculating")
    for name, count in troubles(raw).items():
        print(f"  {name}: {count}")
    print(f"  smallest and largest value: {raw['degrees'].min():g} and {raw['degrees'].max():g}")

    print("\nThree sentences clean it")
    table = clean(raw)
    for name, count in troubles(table).items():
        print(f"  {name}: {count}")

    print("\nOne answer for each month")
    answer = by_month(table)
    print("  month  days  average    min    max")
    for month, row in answer.iterrows():
        print(f"  {month:<5} {row['count']:>5.0f} {row['mean']:>8.1f} {row['min']:>6.1f} {row['max']:>6.1f}")

    print("\nQuestions that need one line")
    print(f"  the warmest month: {answer['mean'].idxmax()}, the coldest: {answer['mean'].idxmin()}")
    print(f"  days with frost: {(table['degrees'] < 0).sum()}")
    print(f"  the hottest day: {table.loc[table['degrees'].idxmax(), 'date']:%d %B}, with {table['degrees'].max():g} degrees")

    print("\nWhat it costs to skip the cleaning")
    print(f"  average of the year, not cleaned: {raw['degrees'].mean():.1f}")
    print(f"  average of the year, cleaned:     {table['degrees'].mean():.1f}")


if __name__ == "__main__":
    main()
