from datetime import date

import matplotlib.pyplot as plt


def get_valid_number(prompt, minimum, maximum):
    while True:
        try:
            number = int(input(prompt))

            if minimum <= number <= maximum:
                return number

            print(f"Enter a number between {minimum} and {maximum}.")

        except ValueError:
            print("Please enter a whole number.")


def get_highest(practice_tests, category):
    highest_value = practice_tests[0][category]

    for test in practice_tests:
        if test[category] > highest_value:
            highest_value = test[category]

    return highest_value


def get_lowest(practice_tests, category):
    lowest_value = practice_tests[0][category]

    for test in practice_tests:
        if test[category] < lowest_value:
            lowest_value = test[category]

    return lowest_value


def get_average(practice_tests, category):
    total_points = 0

    for test in practice_tests:
        total_points += test[category]

    return total_points / len(practice_tests)


def get_count(practice_tests):
    return len(practice_tests)


def save_tests(practice_tests):
    with open("practice_tests.csv", "w") as file:
        for test in practice_tests:
            file.write(
                f"{test['date']},{test['math']},{test['reading']}\n"
            )


def load_tests():
    practice_tests = []

    try:
        with open("practice_tests.csv", "r") as file:
            for line in file:
                test_date, math_score, reading_score = (
                    line.strip().split(",")
                )

                math_score = int(math_score)
                reading_score = int(reading_score)

                test = {
                    "date": test_date,
                    "math": math_score,
                    "reading": reading_score,
                    "total": math_score + reading_score
                }

                practice_tests.append(test)

    except FileNotFoundError:
        pass

    return practice_tests


def show_progress_graph(practice_tests):
    if len(practice_tests) == 0:
        print("No practice tests have been added yet.")
        return

    dates = []
    total_scores = []

    for test in practice_tests:
        dates.append(test["date"])
        total_scores.append(test["total"])

    plt.plot(dates, total_scores, marker="o")
    plt.title("SAT Total Score Progress")
    plt.xlabel("Test Date")
    plt.ylabel("Total Score")
    plt.ylim(400, 1600)
    plt.grid(True)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def display_statistics(practice_tests):
    if len(practice_tests) == 0:
        print("No practice tests have been added yet.")
        return

    first_total = practice_tests[0]["total"]
    latest_total = practice_tests[-1]["total"]
    improvement = latest_total - first_total

    print("\n" + "=" * 45)
    print("                 Statistics")
    print("=" * 45)
    print(f"Number of tests: {get_count(practice_tests)}")
    print(f"Highest total: {get_highest(practice_tests, 'total')}")
    print(f"Lowest total: {get_lowest(practice_tests, 'total')}")
    print(f"Average total: {get_average(practice_tests, 'total'):.2f}")
    print(f"Highest Math: {get_highest(practice_tests, 'math')}")
    print(f"Highest Reading: {get_highest(practice_tests, 'reading')}")
    print(f"Average Math: {get_average(practice_tests, 'math'):.2f}")
    print(f"Average Reading: {get_average(practice_tests, 'reading'):.2f}")
    print(f"First score: {first_total}")
    print(f"Latest score: {latest_total}")

    if improvement > 0:
        print(f"Improvement: +{improvement} points")
    elif improvement < 0:
        print(f"Change: {improvement} points")
    else:
        print("Change: No difference")

    print("=" * 45)


def main():
    practice_tests = load_tests()

    print("=" * 45)
    print("          SAT Analytics Dashboard")
    print("=" * 45)
    print(f"\nLoaded {len(practice_tests)} saved practice test(s).")

    while True:
        print("\n" + "=" * 45)
        print("1. Add Practice Test")
        print("2. View Practice Tests")
        print("3. View Statistics")
        print("4. View Progress Graph")
        print("5. Exit")
        print("=" * 45)

        choice = input("Choose an option: ")

        if choice == "1":
            math_score = get_valid_number(
                "Enter your Math score: ", 200, 800
            )

            reading_score = get_valid_number(
                "Enter your Reading score: ", 200, 800
            )

            total_score = math_score + reading_score

            test = {
                "date": date.today().isoformat(),
                "math": math_score,
                "reading": reading_score,
                "total": total_score
            }

            practice_tests.append(test)
            save_tests(practice_tests)

            print("\nPractice test saved successfully!")
            print(f"Date: {test['date']}")
            print(f"Math: {math_score}")
            print(f"Reading: {reading_score}")
            print(f"Total: {total_score}")

        elif choice == "2":
            if len(practice_tests) == 0:
                print("No practice tests have been added yet.")
            else:
                print("\nPractice Tests")

                for test_number, test in enumerate(practice_tests, start=1):
                    print(
                        f"Test {test_number} ({test['date']}): "
                        f"Math {test['math']}, "
                        f"Reading {test['reading']}, "
                        f"Total {test['total']}"
                    )

        elif choice == "3":
            display_statistics(practice_tests)

        elif choice == "4":
            show_progress_graph(practice_tests)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Please choose 1, 2, 3, 4, or 5.")


if __name__ == "__main__":
    main()