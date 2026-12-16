"""
[모듈 예제] 계산_모듈 모듈 (직접 만든 모듈)

이 파일은 '다른 프로그램에서 가져다 쓰기 위한 모듈'입니다.
안에 있는 함수들을 04_모듈_사용하기.py 에서 import 해서 사용합니다.
"""

# 모듈 안의 변수(상수) - 다른 파일에서 계산_모듈.PI 로 사용 가능
PI = 3.14159


def add(a, b):
    """두 수의 합"""
    return a + b


def subtract(a, b):
    """두 수의 차"""
    return a - b


def multiply(a, b):
    """두 수의 곱"""
    return a * b


def divide(a, b):
    """두 수의 나눗셈. 0으로 나누면 None을 돌려줍니다."""
    if b == 0:
        return None
    return a / b


def circle_area(radius):
    """반지름으로 원의 넓이 계산"""
    return PI * radius * radius


def is_even(n):
    """짝수이면 True, 홀수이면 False"""
    return n % 2 == 0


# ---------------------------------------------------------
# 이 파일을 '직접 실행'했을 때만 아래 코드가 동작합니다.
# 다른 파일에서 import 할 때는 실행되지 않습니다.
# ---------------------------------------------------------
if __name__ == "__main__":
    print("계산_모듈 모듈을 직접 실행했습니다. 간단히 테스트합니다.")
    print("  add(2, 3) =", add(2, 3))
    print("  circle_area(2) =", circle_area(2))
