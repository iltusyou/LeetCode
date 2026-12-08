# LeetCode 本機測試工具：from lc_test import *
from typing import *
from collections import deque, defaultdict, Counter, OrderedDict
from heapq import heappush, heappop, heapify, heappushpop, nlargest, nsmallest
from bisect import bisect_left, bisect_right, insort
from functools import cache, lru_cache, reduce
from itertools import accumulate, combinations, permutations, product, pairwise
from math import inf, floor, ceil, sqrt, gcd, comb, isqrt, log2
import ast, json, inspect, math, heapq, bisect, itertools, functools, string, re


# ---------- LeetCode 資料結構 ----------
class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next
    def __repr__(self):
        return f"linked({to_list(self)})"


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right
    def __repr__(self):
        return f"tree({to_list(self)})"


def linked(vals):
    """[1,2,3] -> ListNode 1->2->3"""
    head = cur = ListNode()
    for v in vals:
        cur.next = ListNode(v)
        cur = cur.next
    return head.next


def tree(vals):
    """LeetCode 層序表示 [1,None,2] -> TreeNode"""
    if not vals or vals[0] is None:
        return None
    root = TreeNode(vals[0])
    q, i = deque([root]), 1
    while q and i < len(vals):
        node = q.popleft()
        for side in ("left", "right"):
            if i < len(vals) and vals[i] is not None:
                child = TreeNode(vals[i])
                setattr(node, side, child)
                q.append(child)
            i += 1
    return root


def to_list(x):
    """ListNode / TreeNode -> list（LeetCode 格式），其他值原樣回傳"""
    if isinstance(x, ListNode):
        out = []
        while x:
            out.append(x.val)
            x = x.next
        return out
    if isinstance(x, TreeNode):
        out, q = [], deque([x])
        while q:
            node = q.popleft()
            if node:
                out.append(node.val)
                q.append(node.left)
                q.append(node.right)
            else:
                out.append(None)
        while out and out[-1] is None:
            out.pop()
        return out
    if isinstance(x, list) and any(isinstance(e, (ListNode, TreeNode)) for e in x):
        return [to_list(e) for e in x]
    return x



# ---------- 直接貼 LeetCode 範例文字 ----------
def _lit(text):
    """LeetCode 寫法的值（null/true/false、JSON）-> Python 值"""
    text = text.strip()
    try:
        return json.loads(text)
    except ValueError:
        return ast.literal_eval(text)


def parse_input(text):
    """'arr = [3,2,2,4,3], target = 3' -> {'arr': [3,2,2,4,3], 'target': 3}"""
    parts, depth, quote, start = [], 0, None, 0
    for i, ch in enumerate(text):
        if quote:
            if ch == quote and text[i - 1] != "\\":
                quote = None
        elif ch in "\"'":
            quote = ch
        elif ch in "[({":
            depth += 1
        elif ch in "])}":
            depth -= 1
        elif ch == "," and depth == 0 and re.match(r"\s*[A-Za-z_]\w*\s*=", text[i + 1:]):
            parts.append(text[start:i])
            start = i + 1
    parts.append(text[start:])
    out = {}
    for part in parts:
        name, _, val = part.partition("=")
        out[name.strip()] = _lit(val)
    return out


def _convert(val, ann):
    """依型別註記把 list 轉成 TreeNode / ListNode"""
    a = str(ann)
    if "TreeNode" in a:
        return [tree(v) for v in val] if "List" in a or "list" in a else tree(val)
    if "ListNode" in a:
        return [linked(v) for v in val] if "List" in a or "list" in a else linked(val)
    return val


def _args_from_text(func, text):
    vals = parse_input(text)
    try:
        params = inspect.signature(func).parameters
        anns = {n: p.annotation for n, p in params.items()}
    except (TypeError, ValueError):
        anns = {}
    return tuple(_convert(v, anns.get(n, "")) for n, v in vals.items())


# ---------- 比對 ----------
def _eq(a, b):
    if isinstance(a, float) or isinstance(b, float):
        try:
            return abs(a - b) <= 1e-5
        except TypeError:
            return False
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(_eq(x, y) for x, y in zip(a, b))
    return a == b


def _sorted_deep(x):
    if isinstance(x, list):
        return sorted((_sorted_deep(e) for e in x), key=repr)
    return x


def _resolve(target):
    """接受 method、函式、class，或 Solution() 實例（自動找唯一的公開方法）"""
    if isinstance(target, type) or inspect.isroutine(target):
        return target
    methods = [n for n in dir(type(target))
               if not n.startswith("_") and callable(getattr(target, n))]
    if len(methods) != 1:
        raise ValueError(f"Solution 有 {len(methods)} 個公開方法 {methods}，請改傳 Solution().方法名")
    return getattr(target, methods[0])


def run(cls, ops, params, expected):
    """舊介面保留：單一設計題測資"""
    test(cls, (ops, params, expected))


def test(target, *cases, inplace=False, any_order=False):
    """
    一般題：test(Solution().method 或 Solution(), (args, expected), ...)
        args 為 tuple 時展開成多個參數，否則當成單一參數
        args 也可以直接貼範例文字："arr = [3,2,2,4,3], target = 3"
    設計題的 ops / params / expected 也可以直接貼 LeetCode 原文字串（含 null）
    設計題：test(MyClass, (ops, params, expected), ...)
    inplace=True   ：函式回傳 None、直接改第一個參數時，拿第一個參數來比
    any_order=True ：答案順序不拘（各層 list 排序後比）
    """
    target = _resolve(target)
    ok = 0
    for i, case in enumerate(cases):
        if isinstance(target, type):          # 設計題：傳 class
            ops, params, expected = (_lit(x) if isinstance(x, str) else x for x in case)
            obj = target(*params[0])
            got = [None] + [to_list(getattr(obj, op)(*p)) for op, p in zip(ops[1:], params[1:])]
            fails = [j for j, (g, e) in enumerate(zip(got, expected)) if not _eq(g, e)]
            if not fails and len(got) == len(expected):
                ok += 1
            else:
                print(f"FAIL case {i}:")
                if len(got) != len(expected):
                    print(f"  長度不同：got {len(got)} 個, expected {len(expected)} 個")
                for j in fails[:5]:
                    print(f"  #{j} {ops[j]}{params[j]}: got {got[j]}, expected {expected[j]}")
            continue
        args, expected = case                 # 一般題：傳 method
        if isinstance(args, str) and "=" in args:   # 直接貼的範例文字
            args = _args_from_text(target, args)
        args = args if isinstance(args, tuple) else (args,)
        ret = target(*args)
        got = to_list(args[0] if inplace else ret)
        if got is None and expected == []:    # 空樹 / 空串列
            got = []
        if any_order:
            same = _eq(_sorted_deep(got), _sorted_deep(expected))
        else:
            same = _eq(got, expected)
        if same:
            ok += 1
        else:
            print(f"FAIL case {i}: got {got}, expected {expected}")
    print(f"{ok}/{len(cases)} passed")
