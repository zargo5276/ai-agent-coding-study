"""
[프로그램 4] 모듈을 만들어 쓰는 프로그램

같은 폴더에 있는 계산_모듈.py (직접 만든 모듈)을 가져와서 사용합니다.
실행: python 04_모듈_사용하기.py

※ 모듈 파일(계산_모듈.py)과 이 파일이 같은 폴더에 있어야 import 할 수 있습니다.
"""

# 직접 만든 모듈 가져오기
import 계산_모듈                              # 계산_모듈.함수이름 으로 사용
from 계산_모듈 import add, circle_area        # 필요한 것만 가져와서 바로 사용


def main():
    print("=== 내가 만든 모듈 사용하기 ===\n")

    # 1) 모듈 전체를 가져온 경우: 모듈이름.함수이름
    print("[1] import 계산_모듈 로 가져온 경우")
    print("  계산_모듈.add(5, 3)      =", 계산_모듈.add(5, 3))
    print("  계산_모듈.multiply(4, 6) =", 계산_모듈.multiply(4, 6))
    print("  계산_모듈.subtract(9, 2) =", 계산_모듈.subtract(9, 2))
    print("  계산_모듈.divide(10, 4)  =", 계산_모듈.divide(10, 4))
    print("  계산_모듈.divide(10, 0)  =", 계산_모듈.divide(10, 0), "(0으로 나누면 None)")
    print()

    # 2) 필요한 함수만 가져온 경우: 바로 함수이름
    print("[2] from 계산_모듈 import add, circle_area 로 가져온 경우")
    print("  add(100, 200)        =", add(100, 200))
    print("  circle_area(3)       =", circle_area(3))
    print()

    # 3) 모듈의 변수(상수) 사용
    print("[3] 모듈의 변수 사용")
    print("  계산_모듈.PI =", 계산_모듈.PI)
    print()

    # 4) 모듈 함수를 활용해서 짝수/홀수 목록 만들기
    print("[4] 모듈 함수로 1~10 중 짝수 찾기")
    evens = [n for n in range(1, 11) if 계산_모듈.is_even(n)]
    print("  짝수:", evens)
    print()

    # 5) 모듈 안의 내용 확인
    print("[5] 모듈에 어떤 함수가 있는지 확인")
    functions = [name for name in dir(계산_모듈) if not name.startswith("_") and callable(getattr(계산_모듈, name))]
    print("  계산_모듈의 함수 목록:", functions)


if __name__ == "__main__":
    main()
