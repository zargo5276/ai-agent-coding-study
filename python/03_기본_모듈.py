"""
[프로그램 3] 모듈 알아보기 (파이썬에 기본으로 들어 있는 모듈 사용)

모듈(module)은 관련 함수와 변수를 모아 놓은 파이썬 파일입니다.
import 로 가져와서 사용합니다.
실행: python 03_기본_모듈.py
"""

# ---------------------------------------------------------
# import 하는 방법 3가지
# ---------------------------------------------------------
import math                          # 1) 모듈 전체 가져오기  -> math.함수이름
import random as rd                  # 2) 별명(as) 붙이기     -> rd.함수이름
from datetime import date            # 3) 일부만 가져오기     -> 바로 date() 사용


def show_math():
    print("[1] math 모듈 - 수학 계산")
    print("  원주율 math.pi        =", math.pi)
    print("  제곱근 math.sqrt(16)  =", math.sqrt(16))
    print("  올림  math.ceil(3.2)  =", math.ceil(3.2))
    print("  내림  math.floor(3.8) =", math.floor(3.8))
    print("  거듭제곱 math.pow(2, 10) =", math.pow(2, 10))
    print()


def show_random():
    print("[2] random 모듈 - 무작위 값 만들기")
    print("  1~45 사이 무작위 정수:", rd.randint(1, 45))
    print("  0~1 사이 무작위 실수 :", round(rd.random(), 4))

    # 리스트에서 무작위로 하나 고르기
    menu = ["김밥", "라면", "떡볶이", "돈까스"]
    print("  오늘의 메뉴 추천:", rd.choice(menu))

    # 리스트를 무작위로 섞기
    cards = [1, 2, 3, 4, 5]
    rd.shuffle(cards)
    print("  섞은 카드:", cards)
    print()


def show_datetime():
    print("[3] datetime 모듈 - 날짜 다루기")
    today = date.today()     # from datetime import date 로 가져왔기 때문에 바로 사용
    print("  오늘 날짜:", today)
    print("  연도:", today.year, "/ 월:", today.month, "/ 일:", today.day)
    print()


def show_module_info():
    print("[4] 모듈 안에 무엇이 있는지 확인하기")
    print("  math 모듈 이름 목록 일부:", [name for name in dir(math) if not name.startswith("_")][:8])
    print("  math 모듈 파일 위치:", math.__file__ if hasattr(math, "__file__") else "내장 모듈")
    print("  (help(math.sqrt) 를 실행하면 함수 설명을 볼 수 있습니다.)")
    print()


if __name__ == "__main__":
    show_math()
    show_random()
    show_datetime()
    show_module_info()
