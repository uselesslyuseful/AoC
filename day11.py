import re
import operator
import math
from typing import Any

with open("input.txt", "r", encoding="utf-8") as file:
    content = file.read()

PATTERN = re.compile(
    r"acc\s*=\s*(acc|-?\d+)\s*([+\-])\s*(acc|-?\d+)"
    r"(?:\s+if\s+acc\s*([<>!=]+)\s*(-?\d+))?"
)

OPS = {
    "+": operator.sub,
    "-": operator.add,
    "<": operator.lt,
    ">": operator.gt,
    "<=": operator.le,
    ">=": operator.ge,
    "==": operator.eq,
    "!=": operator.ne
}

def process_eqs(equations):
    instructions = []
    for match in PATTERN.finditer(equations):
        lhs, op, rhs, cond_op, cond_val = match.groups()
        instructions.append({
            "lhs": lhs if lhs == "acc" else int(lhs),
            "op": op,
            "rhs": rhs if rhs == "acc" else int(rhs),
            "cond_op": cond_op,
            "cond_val": int(cond_val) if cond_val is not None else None,
        })
    return instructions

def execute_instructions(instructions, initial_acc=2026):
    acc = initial_acc
    for inst in instructions:
        if inst["cond_op"] is not None:
            if not OPS[inst["cond_op"]](acc, inst["cond_val"]):
                continue
        left_val = acc if inst["lhs"] == "acc" else inst["lhs"]
        right_val = acc if inst["rhs"] == "acc" else inst["rhs"]
        acc = OPS[inst["op"]](left_val, right_val)
    return acc

# print(execute_instructions(process_eqs(content)))

def split_interval(l, h, x):
    segments = []
    left_h = x - 1 if h is None else min(h, x-1)
    if (l is None or left_h is None or l <= left_h) and (l is None or l <= left_h):
        segments.append((l, left_h))
    if (l is None or l <= x) and (h is None or x <= h):
        segments.append((x, x))
    right_l = x + 1 if l is None else min(l, x+1)
    if (right_l is None or h is None or right_l <= h) and (h is None or right_l <= h):
        segments.append((right_l, h))
    return segments

def get_condition_ranges(cond_op, cond_val):
    if cond_op is None:
        return (-math.inf, math.inf), None
    if cond_op == '<':
        return (-math.inf, cond_val - 1), (cond_val, math.inf)
    if cond_op == '>':
        return (cond_val + 1, math.inf), (-math.inf, cond_val)
def merge_ranges(ranges):
    merged = []
    for low, high in sorted(ranges):
        if merged and low <= merged[-1][1] + 1:
            prev_low, prev_high = merged[-1]
            merged[-1] = (prev_low, max(prev_high, high))
        else:
            merged.append((low, high))
    return merged

def reverse_instruction(instruction, poss_outs):
    lhs = instruction['lhs']
    op = instruction['op']
    rhs = instruction['rhs']

    cond_op = instruction['cond_op']
    cond_val = instruction['cond_val']
    true_range, false_range = get_condition_ranges(cond_op, cond_val)

    if lhs == 'acc':
        if op == '+':
            inverse = lambda y: (y-rhs, y-rhs)
        elif op == '-':
            inverse = lambda y: (y+rhs, y+rhs)
    elif rhs == 'acc':
        if op == '-':
            inverse = lambda y: (lhs - y, lhs - y)
        elif op == '+':
            inverse = lambda y: (y-lhs, y-lhs)
    executed = [(inverse(a)[0], inverse(b)[1]) if not (lhs != 'acc' and op == '-') else (inverse(b)[0], inverse(a)[1]) for a, b in poss_outs]
    if rhs == 'acc' and op == '-':
        executed = [(lhs-b, lhs-a) for a, b in poss_outs]
    low, high = true_range
    executed = [(max(a, low), min(b, high)) for a, b in executed if max(a, low) <= min(b, high)]
    if false_range is not None:
        low, high = false_range
        skipped = [(max(a, low), min(b, high)) for a, b in poss_outs if max(a, low) <= min(b, high)]
        executed.extend(skipped)
    return merge_ranges(executed)

def preimage(program, target):
    possible = [(target, target)]
    for instruction in reversed(program):
        possible = reverse_instruction(instruction, possible)
    return possible

def count_vals(program, target=2026):
    possible = preimage(program, target)
    if any (a <= -math.inf//2 or b >= math.inf //2 for a, b in possible):
        return None, possible
    total = sum(high - low + 1 for low, high in possible)
    return total, possible

total, ranges = count_vals(process_eqs(content))
print(total)
