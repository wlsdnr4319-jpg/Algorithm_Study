"""채점기. 사용법: python check.py <Day 번호> [문제 번호]
예) python check.py 1     -> day01/p1.py, day01/p2.py 채점
    python check.py 1 2   -> day01/p2.py만 채점
"""
import os
import subprocess
import sys
import time
from pathlib import Path

TIME_LIMIT = 2.0
ROOT = Path(__file__).resolve().parent
# Windows에서도 풀이의 입출력을 UTF-8로 맞춰요 (기본값 cp949면 한글이 깨져 오답이 될 수 있어요)
ENV = dict(os.environ, PYTHONIOENCODING="utf-8")


def problem_passes(day_dir, num):
    """조용히 채점해서 모든 테스트를 통과하면 True (progress.py에서 사용)."""
    code = day_dir / f"p{num}.py"
    tests = sorted((day_dir / "tests").glob(f"p{num}_*.in"))
    if not code.exists() or not tests:
        return False
    for t in tests:
        expected = t.with_suffix(".out").read_text(encoding="utf-8").split()
        try:
            r = subprocess.run([sys.executable, str(code)], input=t.read_text(encoding="utf-8"),
                               capture_output=True, text=True, encoding="utf-8", timeout=TIME_LIMIT, env=ENV)
        except subprocess.TimeoutExpired:
            return False
        if r.returncode != 0 or r.stdout.split() != expected:
            return False
    return True


def run_problem(day_dir, num):
    code = day_dir / f"p{num}.py"
    tests = sorted((day_dir / "tests").glob(f"p{num}_*.in"))
    if not code.exists():
        print(f"[p{num}] {code} 파일이 없어요.")
        return
    if not tests:
        print(f"[p{num}] 테스트 파일이 없어요.")
        return
    passed = 0
    for t in tests:
        expected = t.with_suffix(".out").read_text(encoding="utf-8").split()
        start = time.perf_counter()
        try:
            r = subprocess.run([sys.executable, str(code)], input=t.read_text(encoding="utf-8"),
                               capture_output=True, text=True, encoding="utf-8", timeout=TIME_LIMIT, env=ENV)
        except subprocess.TimeoutExpired:
            print(f"  {t.name}: 시간 초과 (> {TIME_LIMIT}초)")
            continue
        elapsed = time.perf_counter() - start
        if r.returncode != 0:
            print(f"  {t.name}: 런타임 에러\n{r.stderr.strip()}")
        elif r.stdout.split() == expected:
            passed += 1
            print(f"  {t.name}: 정답 ({elapsed:.2f}초)")
        else:
            print(f"  {t.name}: 오답")
            print("    기대한 출력:", " ".join(expected)[:200])
            print("    내 출력    :", " ".join(r.stdout.split())[:200])
    print(f"[p{num}] {passed}/{len(tests)} 통과\n")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    day_dir = ROOT / f"day{int(sys.argv[1]):02d}"
    if not day_dir.exists():
        print(f"{day_dir.name} 폴더가 없어요. git pull 했는지 확인하세요.")
        return
    nums = [int(sys.argv[2])] if len(sys.argv) > 2 else [1, 2]
    for n in nums:
        run_problem(day_dir, n)


if __name__ == "__main__":
    main()
