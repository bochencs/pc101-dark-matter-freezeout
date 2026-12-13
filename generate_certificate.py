"""Construct a graded-mesh reciprocal-yield Hermite witness for PC-000101."""

import argparse
import json
from decimal import Decimal as Dec, localcontext
from pathlib import Path


if not __debug__:
    raise SystemExit("Run without Python optimization (-O or -OO).")


PI = Dec("3.1415926535897932384626433832795028841971693993751")
START = Dec("18.86")
CELLS = 4096
DENSITY = (
    ("18.86895694", 149), ("19.5", 133), ("20", 119), ("21", 91),
    ("22", 67), ("23", 47), ("24", 32), ("25", 21), ("26", 17),
    ("27", 15), ("30", 13), ("33", 12), ("36.25", 10),
)


def mesh():
    nodes = [(Dec(pos), Dec(weight)) for pos, weight in DENSITY]
    pieces = []
    total = Dec(0)
    for (left, low), (right, high) in zip(nodes, nodes[1:]):
        area = (right - left) * (high + low) / 2
        pieces.append((total, total + area, left, low, (high - low) / (right - left)))
        total += area
    yield START
    yield Dec("18.86895594")
    index = 0
    for count in range(CELLS - 1):
        target = count * total / (CELLS - 2)
        while target > pieces[index][1]:
            index += 1
        base, _, left, low, slope = pieces[index]
        area = target - base
        offset = 2 * area / (low + (low**2 + 2 * slope * area).sqrt())
        yield (left + offset).quantize(Dec("1e-12"))


def equilibrium(position):
    scale = Dec("1.22e12") * (PI / 45).sqrt() * 45 / (200 * PI**4)
    factor = scale * position**2 * (-position).exp() * (PI / (2 * position)).sqrt()

    def scaled_bessel(order):
        partial = term = Dec(1)
        for degree in range(1, 36):
            term *= (4 * order**2 - (2 * degree - 1)**2) / (8 * degree * position)
            partial += term
        return factor * partial

    return scaled_bessel(2), -scaled_bessel(1)


def initial_state():
    def condition(position):
        value, slope = equilibrium(position)
        scaled = (value**2 - position**2 * slope).sqrt()
        derivative = (2 * value * slope - 5 * position * slope - position**2 * value) / (2 * scaled)
        return derivative - slope, 1 / scaled

    lower, upper = Dec("18.86895"), Dec("18.86896")
    initial_sign = condition(lower)[0]
    if initial_sign * condition(upper)[0] >= 0:
        raise ArithmeticError("Initial root not bracketed")
    for _ in range(80):
        mid = (lower + upper) / 2
        if initial_sign * condition(mid)[0] > 0:
            lower = mid
        else:
            upper = mid
    return mid, condition(mid)[1]


def step(position, value, distance):
    energy, derivative = equilibrium(position)
    eq_coeff = [energy, derivative]
    yield_coeff = [value]
    product = []
    for degree in range(12):
        if degree >= 2:
            prev = degree - 1
            numerator = prev * (4 - prev) * eq_coeff[-1] + position * eq_coeff[-2]
            if degree > 2:
                numerator += eq_coeff[-3]
            eq_coeff.append(numerator / (position * degree * prev))
        product.append(sum(first * second for first, second in zip(eq_coeff, reversed(yield_coeff))))
        rhs = int(degree == 0) - sum(first * second for first, second in zip(product, reversed(product)))
        rhs -= 2 * position * degree * yield_coeff[-1]
        if degree >= 2:
            rhs -= (degree - 1) * yield_coeff[-2]
        yield_coeff.append(rhs / ((degree + 1) * position**2))
    result = Dec(0)
    for coeff in reversed(yield_coeff):
        result = result * distance + coeff
    return result, yield_coeff[1]


def balance_first_cell(rows):
    left, value, slope = rows[0]
    right, end, final_slope = rows[1]
    width = right - left
    mid = (left + right) / 2
    center = (value + end) / 2 + width * (slope - final_slope) / 8
    first = 3 * (end - value) / (2 * width) - (slope + final_slope) / 4
    second = (final_slope - slope) / width
    energy, derivative = equilibrium(mid)
    factor = energy / mid
    product = center * factor
    product_prime = first * factor + center * (derivative - factor) / mid
    defect_prime = second + 2 / mid**3 + 2 * product * product_prime
    correction = width * defect_prime / 2
    rows[0][2] += correction
    rows[1][2] -= correction


def certificate():
    with localcontext() as context:
        context.prec = 45
        positions = list(mesh())
        root, value = initial_state()
        if not positions[0] < root < positions[1]:
            raise ArithmeticError("First cell must contain the starting root")
        value, _ = step(root, value, START - root)
        rows = []
        for position, end in zip(positions, positions[1:] + positions[-1:]):
            next_value, slope = step(position, value, end - position)
            rows.append([position, value, slope])
            value = next_value
        balance_first_cell(rows)
        knots = [[f"{pos:.12f}", f"{val:.24f}", f"{slope:.24f}"] for pos, val, slope in rows]
        return {"interval": ["1.011453289525139", "1.011453289724861"], "knots": knots}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parent / "submission")
    args = parser.parse_args()
    data = certificate()
    rows = ",\n    ".join(map(json.dumps, data["knots"]))
    text = '{\n  "interval": ' + json.dumps(data["interval"]) + ',\n  "knots": [\n    ' + rows + '\n  ]\n}\n'
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "certificate.json").write_bytes(text.encode("ascii"))


if __name__ == "__main__":
    main()
