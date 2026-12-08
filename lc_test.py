from collections import deque
from typing import List
from collections import defaultdict
from math import floor

def run(cls, ops, params, expected):
    obj = cls(*params[0])
    out = [None]
    for op, p in zip(ops[1:], params[1:]):
        out.append(getattr(obj, op)(*p))
    for i, (got, exp) in enumerate(zip(out, expected)):
        if got != exp:
            print(f"#{i} {ops[i]}{params[i]}: got {got}, expected {exp}")
    print("PASS" if out == expected else "FAIL")

def test(target, *cases):
    ok = 0
    for i, case in enumerate(cases):
        if isinstance(target, type):          # 設計題：傳 class
            ops, params, expected = case
            obj = target(*params[0])
            got = [None] + [getattr(obj, op)(*p) for op, p in zip(ops[1:], params[1:])]
        else:                                  # 一般題：傳 method
            args, expected = case
            got = target(*args) if isinstance(args, tuple) else target(args)
        if got == expected:
            ok += 1
        else:
            print(f"FAIL case {i}: got {got}, expected {expected}")
    print(f"{ok}/{len(cases)} passed")