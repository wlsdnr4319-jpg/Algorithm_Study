"""진도 확인: python progress.py

매일 아침 자동 업데이트 규칙 (푸시하지 않아도 돼요):
  - 이미 열려 있는 모든 Day의 정답(solution/)을 공개해요. (어제 연 Day의 정답이 오늘 아침에 나와요)
  - 새 Day를 하나 열어요.
  - 단, 여러 Day를 풀고 푸시했다면 "완료한 마지막 Day + 1"까지 한 번에 열어요.

완료 조건 (푸시했을 때만 의미 있음):
  1) dayNN/p1.py, p2.py가 모든 테스트를 통과, 또는
  2) README 커리큘럼 표의 완료 칸을 [x]로 체크
"""
import json
import re
import sys
from pathlib import Path

from check import problem_passes

ROOT = Path(__file__).resolve().parent
LAST_DAY = 56


def readme_checked():
    done = set()
    for line in (ROOT / "README.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|.*\|\s*\[[xX]\]\s*\|\s*$", line)
        if m:
            done.add(int(m.group(1)))
    return done


def status():
    checked = readme_checked()
    days = sorted(int(d.name[3:]) for d in ROOT.glob("day[0-9][0-9]") if d.is_dir())
    rows = []
    for n in days:
        if n == 0:
            continue
        d = ROOT / f"day{n:02d}"
        p1, p2 = problem_passes(d, 1), problem_passes(d, 2)
        rows.append({"day": n, "p1": p1, "p2": p2, "checked": n in checked,
                     "done": (p1 and p2) or n in checked,
                     "solution": (d / "solution").is_dir()})
    last_done = max((r["day"] for r in rows if r["done"]), default=0)
    last_open = max(days, default=0)
    target = min(max(last_open + 1, last_done + 1), LAST_DAY)
    return {
        "rows": rows,
        "last_done": last_done,
        "last_open": last_open,
        "days_to_create": list(range(last_open + 1, target + 1)),
        "solutions_to_publish": [r["day"] for r in rows if not r["solution"]],
    }


def main():
    st = status()
    if "--json" in sys.argv:
        print(json.dumps(st, ensure_ascii=False))
        return
    mark = lambda b: "O" if b else "-"
    print("Day | p1 | p2 | README체크 | 완료 | 정답공개")
    for r in st["rows"]:
        print(f"{r['day']:>3} |  {mark(r['p1'])} |  {mark(r['p2'])} |     {mark(r['checked'])}      |  "
              f"{mark(r['done'])}  |    {mark(r['solution'])}")
    print()
    print(f"완료한 마지막 Day: {st['last_done']}")
    if st["days_to_create"]:
        print(f"다음 자동 업데이트에서 열릴 Day: {', '.join(map(str, st['days_to_create']))}")
    else:
        print(f"Day {st['last_open']}까지 모두 열렸어요.")
    if st["solutions_to_publish"]:
        print(f"다음 자동 업데이트에서 정답이 공개될 Day: {', '.join(map(str, st['solutions_to_publish']))}")


if __name__ == "__main__":
    main()
