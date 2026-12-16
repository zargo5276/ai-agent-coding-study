"""
[프로그램 1] 리스트, 튜플, 셋, 딕셔너리 알아보기

각 자료형의 특징을 보여주고, 자주 쓰는 기능을 예제로 실행합니다.
실행: python 01_자료형.py
"""


def show_list():
    print("=" * 40)
    print("1. 리스트(list) - 순서가 있고, 값을 바꿀 수 있음(변경 가능)")
    print("=" * 40)

    # 리스트는 대괄호 [ ] 로 만듭니다.
    fruits = ["사과", "바나나", "포도"]
    print("처음 리스트:", fruits)

    # 인덱스(순서 번호)는 0부터 시작합니다.
    print("첫 번째 항목:", fruits[0])   # 사과
    print("마지막 항목:", fruits[-1])   # 포도

    # 추가 / 삭제 / 수정이 자유롭습니다.
    fruits.append("딸기")               # 맨 뒤에 추가
    fruits.insert(1, "오렌지")          # 1번 위치에 끼워 넣기
    fruits.remove("바나나")             # 값으로 삭제
    fruits[0] = "키위"                  # 값 수정
    print("수정 후 리스트:", fruits)

    # 길이와 포함 여부 확인
    print("개수:", len(fruits))
    print("'포도'가 들어있나요?", "포도" in fruits)

    # 슬라이싱: 일부분만 잘라내기 [시작:끝] (끝 번호는 포함하지 않음)
    numbers = [10, 20, 30, 40, 50]
    print("앞에서 3개:", numbers[:3])   # [10, 20, 30]
    print("합계:", sum(numbers))
    print()


def show_tuple():
    print("=" * 40)
    print("2. 튜플(tuple) - 순서가 있고, 한 번 만들면 못 바꿈(변경 불가)")
    print("=" * 40)

    # 튜플은 소괄호 ( ) 로 만듭니다. (괄호 없이 콤마로만 써도 튜플이 됩니다)
    point = (3, 5)
    print("좌표:", point)
    print("x 값:", point[0], "/ y 값:", point[1])

    # 값을 바꾸려고 하면 오류가 발생합니다.
    try:
        point[0] = 10
    except TypeError as e:
        print("튜플은 수정할 수 없습니다 ->", e)

    # 여러 변수에 한 번에 나눠 담기 (언패킹)
    name, age, city = ("홍길동", 20, "서울")
    print(f"언패킹: 이름={name}, 나이={age}, 도시={city}")

    # 리스트보다 가볍고, 바뀌면 안 되는 값(좌표, 날짜 등)에 적합합니다.
    print()


def show_set():
    print("=" * 40)
    print("3. 셋(set) - 중복을 허용하지 않고, 순서가 없음")
    print("=" * 40)

    # 셋은 중괄호 { } 로 만듭니다. 같은 값은 한 번만 저장됩니다.
    colors = {"빨강", "파랑", "빨강", "초록", "파랑"}
    print("중복 제거된 셋:", colors)
    print("개수:", len(colors))

    # 값 추가 / 삭제
    colors.add("노랑")
    colors.discard("초록")
    print("추가·삭제 후:", colors)

    # 집합 연산: 합집합, 교집합, 차집합
    a = {1, 2, 3, 4}
    b = {3, 4, 5, 6}
    print("합집합 (a | b):", a | b)   # {1, 2, 3, 4, 5, 6}
    print("교집합 (a & b):", a & b)   # {3, 4}
    print("차집합 (a - b):", a - b)   # {1, 2}

    # 리스트의 중복을 없애는 가장 쉬운 방법
    numbers = [1, 2, 2, 3, 3, 3]
    print("리스트 중복 제거:", list(set(numbers)))
    print()


def show_dict():
    print("=" * 40)
    print("4. 딕셔너리(dict) - 키(key)와 값(value)을 짝지어 저장")
    print("=" * 40)

    # 딕셔너리는 중괄호 { 키: 값 } 형태로 만듭니다.
    student = {
        "이름": "김철수",
        "나이": 21,
        "전공": "컴퓨터공학",
    }
    print("전체:", student)

    # 키로 값 꺼내기
    print("이름:", student["이름"])
    print("나이:", student.get("나이"))                 # 없는 키라도 오류 없이 None
    print("학년(없는 키):", student.get("학년", "정보 없음"))

    # 값 추가 / 수정 / 삭제
    student["학년"] = 3        # 추가
    student["나이"] = 22       # 수정
    del student["전공"]        # 삭제
    print("수정 후:", student)

    # 키, 값, 짝을 꺼내서 반복하기
    print("키 목록:", list(student.keys()))
    print("값 목록:", list(student.values()))
    for key, value in student.items():
        print(f"   {key} -> {value}")
    print()


if __name__ == "__main__":
    show_list()
    show_tuple()
    show_set()
    show_dict()
