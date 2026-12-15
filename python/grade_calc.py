"""학점 계산기

과목명, 학점, 성적(A+ ~ F)을 입력받아 평균 평점(GPA)을 계산합니다.
평점 기준: 4.5 만점 (국내 대학 일반 기준)
"""

GRADE_POINTS = {
    "A+": 4.5,
    "A0": 4.0,
    "B+": 3.5,
    "B0": 3.0,
    "C+": 2.5,
    "C0": 2.0,
    "D+": 1.5,
    "D0": 1.0,
    "F": 0.0,
}


def parse_grade(text: str) -> str:
    """입력한 성적을 표준 표기(예: a+ -> A+, b0 -> B0)로 바꿉니다."""
    return text.strip().upper()


def calculate_gpa(courses: list[tuple[str, float, str]]) -> float:
    """(과목명, 학점, 성적) 목록으로 평균 평점을 계산합니다."""
    total_credits = sum(credit for _, credit, _ in courses)
    if total_credits == 0:
        return 0.0
    weighted = sum(GRADE_POINTS[grade] * credit for _, credit, grade in courses)
    return weighted / total_credits


def main() -> None:
    print("=== 학점 계산기 ===")
    print(f"성적 종류: {', '.join(GRADE_POINTS)}")
    print("과목을 하나씩 입력하세요. 입력을 끝내려면 과목명에 q를 입력하세요.\n")

    courses: list[tuple[str, float, str]] = []

    while True:
        name = input("과목명 (q: 종료): ").strip()
        if name.lower() == "q":
            break

        try:
            credit = float(input("학점 (예: 3): "))
            if credit <= 0:
                raise ValueError
        except ValueError:
            print("학점은 0보다 큰 숫자로 입력해주세요.\n")
            continue

        grade = parse_grade(input("성적 (예: A+, B0, F): "))
        if grade not in GRADE_POINTS:
            print("올바른 성적이 아닙니다. 다시 입력해주세요.\n")
            continue

        courses.append((name, credit, grade))
        print(f"  -> '{name}' 추가됨\n")

    if not courses:
        print("입력된 과목이 없습니다.")
        return

    total_credits = sum(credit for _, credit, _ in courses)
    gpa = calculate_gpa(courses)

    print("\n=== 결과 ===")
    for name, credit, grade in courses:
        print(f"  {name:<15} {credit:>4g}학점  {grade}")
    print(f"\n  총 학점 : {total_credits:g}")
    print(f"  평균 평점 : {gpa:.2f} / 4.5")


if __name__ == "__main__":
    main()
