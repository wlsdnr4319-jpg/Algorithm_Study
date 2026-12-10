import sys                      # 빠른 입력 도구를 불러와요
input = sys.stdin.readline      # 앞으로 input()은 빠른 입력을 써요

a, b = map(int, input().split())  # "3 4" -> ["3", "4"] -> 3, 4 -> a=3, b=4
print(a + b, a * b)               # 쉼표로 구분하면 공백으로 띄워 출력: "7 12"
