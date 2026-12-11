"""진도 확인: python progress.py

각 Day가 '완료'인지 보여줘요. 완료 조건은 둘 중 하나예요.
  1) dayNN/p1.py, p2.py가 모든 테스트를 통과 (python check.py N 이 모두 정답)
  2) README 커리큘럼 표에서 그 Day의 완료 칸을 [x]로 체크 (못 풀었지만 넘어가고 싶을 때)

매일 아침 자동 업데이트는 이 결과를 보고,
  - 완료한 Day 중 가장 큰 번호가 n이면 Day n+1까지 열어 주고
  - 완료한 Day의 정답(solution/)을 공개해요.
GitHub에 푸시해야 자동 업데이트가 볼 수 있어요.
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
    target = min(last_done + 1, LAST_DAY)
    return {
        "rows": rows,
        "last_done": last_done,
        "last_open": last_open,
        "days_to_create": list(range(last_open + 1, target + 1)),
        "solutions_to_publish": [r["day"] for r in rows if r["done"] and not r["solution"]],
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
        print(f"Day {st['last_open']}까지 열려 있어요. Day {st['last_open']} 문제를 다 풀고 푸시하면 다음 날 아침에 다음 Day가 열려요.")
    if st["solutions_to_publish"]:
        print(f"다음 자동 업데이트에서 정답이 공개될 Day: {', '.join(map(str, st['solutions_to_publish']))}")


if __name__ == "__main__":
    main()
