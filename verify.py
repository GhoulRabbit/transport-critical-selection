"""Exact finite transportation and displacement checks, using Python 3."""

from fractions import Fraction as F
from itertools import permutations, product
from math import lcm


def distance2(x, y):
    return sum((a - b) ** 2 for a, b in zip(x, y))


def assignment_matrix(source, target):
    costs = [[distance2(x, y) for y in target] for x in source]
    denominator = lcm(*(value.denominator for row in costs for value in row))
    return [[int(value * denominator) for value in row] for row in costs], denominator


def all_costs(source, target):
    matrix, den = assignment_matrix(source, target)
    costs = {p: sum(matrix[i][j] for i, j in enumerate(p))
             for p in permutations(range(len(source)))}
    return costs, den


def segment_atom(w, sign, s, v):
    x = 3*w/2 + sign*w*s/8 + (v-F(1, 2))*w*abs(s)/32
    y = (F(3, 4) if sign > 0 else 0) + w*v/4
    return (x, y)


def routing_checks():
    # Condition on two blocks of relative mass 2 to 1. Four and two
    # equal-weight atoms respectively preserve both the mass and the ranks.
    inputs = [F(-1), -F(1, 2**120), F(0), F(1, 4), F(1)]
    tested = least = 0
    for signs in product(inputs, repeat=2):
        source, target, labels, left_indices = [], [], [], []
        for n, (w, m, s) in enumerate(zip((F(1, 2), F(1, 4)), (4, 2), signs)):
            offset = len(source)
            left_indices.append(range(offset, offset + m//2))
            for j in range(m):
                source.append((w + w*F(2*j+1, 2*m), F(0)))
            for sign in (-1, 1):
                segment = [segment_atom(w, sign, s, F(2*j+1, m)) for j in range(m//2)]
                assert sum(x for x, _ in segment) / len(segment) == 3*w/2 + sign*w*s/8
                for pt in segment:
                    assert F(135,100)*w <= pt[0] <= F(165,100)*w
                    target.append(pt)
                    labels.append((n, sign))
        costs, _ = all_costs(source, target)
        optimum = min(costs.values())
        routings = set()
        for assignment, cost in costs.items():
            if cost != optimum:
                continue
            least += 1
            for i, j in enumerate(assignment):
                assert labels[j][0] == (0 if i < 4 else 1)
            upper_counts = tuple(sum(labels[assignment[i]][1] > 0 for i in indices)
                                 for indices in left_indices)
            for count, indices, s in zip(upper_counts, left_indices, signs):
                if s:
                    assert count == (len(indices) if s < 0 else 0)
            routings.add(upper_counts)
        choices = [((0,) if s > 0 else (len(idx),) if s < 0 else (0, len(idx)))
                   for s, idx in zip(signs, left_indices)]
        assert set(product(*choices)) <= routings
        tested += len(costs)
    return tested, least


def exposure_checks():
    configurations = [
        ([(0, 0), (1, 0), (2, 0), (3, 0)], [(0, 3), (0, 2), (1, 1), (1, 0)]),
        ([(0, 0), (0, 2), (1, 0), (2, 1)], [(2, 0), (1, 1), (2, 2), (0, 2)]),
    ]
    tested = equal_positive = 0
    for source, target in configurations:
        costs, source_den = all_costs(source, target)
        best = min(costs.values())
        for opt, cost in costs.items():
            if cost != best:
                continue
            y = [target[j] for j in opt]
            for eps in (F(1, 11), F(1, 2), F(6, 7)):
                z = [tuple(eps*a+(1-eps)*b for a, b in zip(xi, yi))
                     for xi, yi in zip(source, y)]
                unique_plan = [x+zi for x, zi in zip(source, z)]
                ref = sum(distance2(x, zi) for x, zi in zip(source, z))
                for p in permutations(range(len(source))):
                    # p indexes the alternative source sent to each fixed z.
                    plan = [source[j]+zi for j, zi in zip(p, z)]
                    gap = sum(distance2(source[j], zi) for j, zi in zip(p, z)) - ref
                    xcost = sum(distance2(source[j], x) for j, x in zip(p, source))
                    old_gap = sum(distance2(source[j], yi) for j, yi in zip(p, y)) - F(best, source_den)
                    assert gap == eps*xcost + (1-eps)*old_gap
                    distances, den = all_costs(plan, unique_plan)
                    squared_transport = F(min(distances.values()), den)
                    assert gap >= eps*squared_transport
                    assert (gap == 0) == (squared_transport == 0)
                    equal_positive += gap == eps*xcost and xcost > 0
                    tested += 1
    assert equal_positive > 0
    return tested, equal_positive


def quantile_checks():
    samples = [(0, 0, 2, 3), (0, 1, 1, 2), (1, 1, 1, 3), (0, 1, 2, 4)]
    tested = 0
    for a, b, c, d in product(samples, repeat=4):
        source, target = list(zip(a, b)), list(zip(c, d))
        costs, den = all_costs(source, target)
        marginal_sum = sum((x-y)**2 for x, y in zip(a,c)) + sum((x-y)**2 for x,y in zip(b,d))
        assert min(costs.values()) == den*marginal_sum
        tested += 1
    return tested


if __name__ == "__main__":
    assignments, minimizers = routing_checks()
    exposures, sharp_gluings = exposure_checks()
    print(f"Two-block routing: {assignments} assignments, all {minimizers} minimizers checked.")
    print(f"Displacement gap: {exposures} competitors checked with exact plan distances; "
          f"{sharp_gluings} nontrivial equalities in the gluing bound.")
    print(f"One-dimensional isometry: {quantile_checks()} quadruples of atomic marginals.")
