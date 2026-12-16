"""
[프로그램 5] 여러 가지 파일 입출력

파일에 글을 쓰고(출력), 읽고(입력), 추가하고, CSV / JSON / 바이너리 형식까지 다룹니다.
모든 예제 파일은 'files_demo' 폴더 안에 만들어집니다.
실행: python 05_파일_입출력.py
"""

import csv
import json
import os

# 파일을 저장할 폴더 (없으면 자동으로 만듭니다)
DEMO_DIR = "files_demo"
os.makedirs(DEMO_DIR, exist_ok=True)


def write_text():
    """[1] 텍스트 쓰기 - 'w' 모드: 기존 내용을 지우고 새로 씁니다."""
    print("[1] 텍스트 파일 쓰기 (w 모드)")
    path = os.path.join(DEMO_DIR, "hello.txt")

    # with 구문: 블록이 끝나면 파일을 자동으로 닫아 줍니다.
    # encoding="utf-8" 을 쓰면 한글이 깨지지 않습니다.
    with open(path, "w", encoding="utf-8") as f:
        f.write("안녕하세요!\n")
        f.write("파이썬 파일 입출력 예제입니다.\n")
    print("  저장 완료:", path)
    print()


def append_text():
    """[2] 텍스트 추가하기 - 'a' 모드: 기존 내용 뒤에 덧붙입니다."""
    print("[2] 텍스트 파일 추가 (a 모드)")
    path = os.path.join(DEMO_DIR, "hello.txt")

    with open(path, "a", encoding="utf-8") as f:
        f.write("이 줄은 맨 뒤에 추가되었습니다.\n")
    print("  추가 완료")
    print()


def read_all():
    """[3] 파일 전체를 한 번에 읽기 - 'r' 모드 (read)"""
    print("[3] 파일 전체 읽기 (read)")
    path = os.path.join(DEMO_DIR, "hello.txt")

    with open(path, "r", encoding="utf-8") as f:
        content = f.read()          # 파일 전체를 문자열 하나로 읽음
    print(content)


def read_lines():
    """[4] 한 줄씩 읽기 - for 반복문으로 읽으면 큰 파일도 효율적으로 처리됩니다."""
    print("[4] 한 줄씩 읽기 (줄 번호 붙이기)")
    path = os.path.join(DEMO_DIR, "hello.txt")

    with open(path, "r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            # strip(): 줄 끝의 줄바꿈 문자(\n)를 제거합니다.
            print(f"  {line_no}줄: {line.strip()}")
    print()


def read_error_handling():
    """[5] 없는 파일을 읽을 때 오류 처리하기"""
    print("[5] 없는 파일 읽기 (오류 처리)")
    path = os.path.join(DEMO_DIR, "no_such_file.txt")
    try:
        with open(path, "r", encoding="utf-8") as f:
            f.read()
    except FileNotFoundError:
        print("  파일이 없습니다. 프로그램이 멈추지 않고 이렇게 처리할 수 있습니다.")
    print()


def write_csv():
    """[6] CSV 파일 쓰기 - 엑셀에서 열 수 있는 표 형식 파일"""
    print("[6] CSV 파일 쓰기 / 읽기")
    path = os.path.join(DEMO_DIR, "students.csv")

    rows = [
        ["이름", "국어", "영어", "수학"],
        ["김철수", 90, 85, 77],
        ["이영희", 88, 95, 92],
    ]
    # newline="" 은 csv 모듈에서 줄바꿈이 두 번 생기는 것을 막아 줍니다.
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)
    print("  CSV 저장 완료:", path)

    # CSV 읽기
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        for row in reader:
            print("  ", row)
    print()


def write_json():
    """[7] JSON 파일 쓰기 / 읽기 - 딕셔너리 데이터를 그대로 저장할 수 있습니다."""
    print("[7] JSON 파일 쓰기 / 읽기")
    path = os.path.join(DEMO_DIR, "profile.json")

    profile = {"이름": "홍길동", "나이": 25, "취미": ["독서", "여행"]}

    # json.dump: 파이썬 자료 -> 파일
    # ensure_ascii=False: 한글을 그대로 저장
    with open(path, "w", encoding="utf-8") as f:
        json.dump(profile, f, ensure_ascii=False, indent=4)
    print("  JSON 저장 완료:", path)

    # json.load: 파일 -> 파이썬 딕셔너리
    with open(path, "r", encoding="utf-8") as f:
        loaded = json.load(f)
    print("  다시 읽은 데이터:", loaded)
    print("  이름만 꺼내기:", loaded["이름"])
    print()


def binary_copy():
    """[8] 바이너리(이진) 파일 - 이미지, 음악 등 글자가 아닌 파일을 다룰 때 씁니다. 'wb' / 'rb' 모드"""
    print("[8] 바이너리 파일 쓰기 / 읽기 (wb, rb)")
    path = os.path.join(DEMO_DIR, "data.bin")

    data = bytes([0, 1, 2, 255, 128])     # 숫자 바이트 묶음
    with open(path, "wb") as f:           # 'wb': 바이너리 쓰기
        f.write(data)

    with open(path, "rb") as f:           # 'rb': 바이너리 읽기
        read_back = f.read()
    print("  저장한 데이터:", list(data))
    print("  읽은 데이터  :", list(read_back))
    print()


def file_info():
    """[9] 파일 정보 확인 - 존재 여부, 크기"""
    print("[9] 파일 정보 확인")
    path = os.path.join(DEMO_DIR, "hello.txt")
    print("  파일 존재 여부:", os.path.exists(path))
    print("  파일 크기(바이트):", os.path.getsize(path))
    print()


def main():
    write_text()
    append_text()
    read_all()
    print()
    read_lines()
    read_error_handling()
    write_csv()
    write_json()
    binary_copy()
    file_info()
    print(f"※ 예제 파일들은 '{DEMO_DIR}' 폴더에 저장되어 있습니다.")


if __name__ == "__main__":
    main()
