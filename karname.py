WIDTH = 44


def is_valid_name(text):
    """Return True if text contains only letters and spaces."""
    return text != "" and text.replace(" ", "").isalpha()


def read_student_name():
    """Read a valid student name, or return 'end' to finish."""
    while True:
        raw = input("Student name: ").strip()
        if raw.lower() == "end":
            return "end"
        if is_valid_name(raw):
            return raw.title()
        print("Use letters and spaces only.")


def read_score(prompt):
    """Read an integer score between 0 and 20."""
    while True:
        text = input(prompt).strip()
        if text.isdecimal():
            score = int(text)
            if 0 <= score <= 20:
                return score
        print("Enter a whole number between 0 and 20.")


def grade(average):
    """Return the letter grade for a given average."""
    if average >= 17:
        return "A"
    if average >= 14:
        return "B"
    if average >= 10:
        return "C"
    return "F"


def print_report(report, student_count, class_avg, best_name, best_avg, passed_count, count_a, count_b, count_c, count_f):
    """Print the final report card table and class statistics."""
    print()
    print(" REPORT CARD ".center(WIDTH, "="))
    print(f"{'Name':<18}{'Avg':>8}{'Grade':>8}")
    print("-" * WIDTH)
    print(report, end="")
    print("-" * WIDTH)
    print(f"Students       : {student_count}")
    print(f"Class average  : {class_avg:.2f}")
    print(f"Best student   : {best_name} ({best_avg:.2f})")
    print(f"Passed         : {passed_count}")
    print(f"A/B/C/F        : {count_a}/{count_b}/{count_c}/{count_f}")


def main():
    report = ""
    student_count = 0
    total_scores = 0
    passed_count = 0
    count_a = 0
    count_b = 0
    count_c = 0
    count_f = 0

    best_name = ""
    best_avg = -1.0

    while True:
        name = read_student_name()
        if name == "end":
            break

        s1 = read_score("Score 1 (0-20): ")
        s2 = read_score("Score 2 (0-20): ")
        s3 = read_score("Score 3 (0-20): ")

        avg = round((s1 + s2 + s3) / 3, 2)
        letter = grade(avg)

        student_count += 1
        total_scores += s1 + s2 + s3

        if avg >= 10:
            passed_count += 1

        if letter == "A":
            count_a += 1
        elif letter == "B":
            count_b += 1
        elif letter == "C":
            count_c += 1
        else:
            count_f += 1

        if avg > best_avg:
            best_avg = avg
            best_name = name

        short_name = name[:16]
        report += f"{short_name:<18}{avg:>8.2f}{letter:>8}\n"
        print(f"Saved: {name} -> {avg:.2f} ({letter})")

    if student_count == 0:
        print("No students were recorded.")
        return

    class_avg = round(total_scores / (student_count * 3), 2)
    print_report(
        report,
        student_count,
        class_avg,
        best_name,
        best_avg,
        passed_count,
        count_a,
        count_b,
        count_c,
        count_f,
    )


if __name__ == "__main__":
    main()
