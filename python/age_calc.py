"""나이 계산 프로그램

생년월일을 입력받아 만 나이, 세는 나이, 태어난 후 경과 일수를 계산합니다.
"""

from datetime import date, datetime


def parse_birth_date(text: str) -> date:
    """'YYYY-MM-DD' 또는 'YYYY.MM.DD' 형식의 문자열을 date로 변환합니다."""
    normalized = text.strip().replace(".", "-").replace("/", "-")
    return datetime.strptime(normalized, "%Y-%m-%d").date()


def korean_age(birth: date, today: date) -> int:
    """세는 나이(태어나면 1살, 해가 바뀔 때마다 1살 추가)를 계산합니다."""
    return today.year - birth.year + 1


def international_age(birth: date, today: date) -> int:
    """만 나이(생일이 지나야 1살 추가)를 계산합니다."""
    age = today.year - birth.year
    if (today.month, today.day) < (birth.month, birth.day):
        age -= 1
    return age


def days_lived(birth: date, today: date) -> int:
    """태어난 날부터 오늘까지의 일수를 계산합니다."""
    return (today - birth).days


def main() -> None:
    print("=== 나이 계산기 ===")
    while True:
        text = input("생년월일을 입력하세요 (예: 2000-01-31, 종료: q): ")
        if text.strip().lower() == "q":
            print("종료합니다.")
            return

        try:
            birth = parse_birth_date(text)
        except ValueError:
            print("형식이 올바르지 않습니다. 'YYYY-MM-DD' 형식으로 다시 입력해주세요.\n")
            continue

        today = date.today()
        if birth > today:
            print("생년월일이 미래입니다. 다시 입력해주세요.\n")
            continue

        print(f"  만 나이        : {international_age(birth, today)}살")
        print(f"  세는 나이      : {korean_age(birth, today)}살")
        print(f"  태어난 후 일수 : {days_lived(birth, today):,}일\n")


if __name__ == "__main__":
    main()
