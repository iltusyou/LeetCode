from typing import List

def run(cls, ops, params, expected):
    obj = cls(*params[0])
    out = [None]
    for op, p in zip(ops[1:], params[1:]):
        out.append(getattr(obj, op)(*p))
    for i, (got, exp) in enumerate(zip(out, expected)):
        if got != exp:
            print(f"#{i} {ops[i]}{params[i]}: got {got}, expected {exp}")
    print("PASS" if out == expected else "FAIL")

