from pathlib import Path


def merge_intervals(intervals):
    """Return sorted, disjoint inclusive intervals."""
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged


def clip(intervals, low=None, high=None):
    """Intersect intervals with the inclusive range [low, high]."""
    result = []
    for start, end in intervals:
        if low is not None:
            start = max(start, low)
        if high is not None:
            end = min(end, high)
        if start <= end:
            result.append((start, end))
    return result


def parse_instruction(line):
    _, right_hand_side = line.split(" = ")
    command, *condition = right_hand_side.split(" if ")

    if command.startswith("acc + "):
        operation = "add"
        value = int(command.removeprefix("acc + "))
    else:
        operation = "subtract"
        value = int(command.removesuffix(" - acc"))

    if condition:
        _, comparator, threshold = condition[0].split()
        condition = comparator, int(threshold)
    else:
        condition = None

    return operation, value, condition


def previous_values(outputs, operation, value, condition):
    """Return all accumulator values that can produce ``outputs``.

    ``outputs`` is a union of intervals, not a set of individual integers.
    Both inverse operations preserve intervals: addition translates them and
    subtraction reflects them. A conditional instruction then merely clips
    the active and skipped branches at its threshold.
    """
    if operation == "add":
        # output = input + value  ->  input = output - value
        active = [(start - value, end - value) for start, end in outputs]
    else:
        # output = value - input  ->  input = value - output
        # Iterate in reverse so reflected intervals remain sorted.
        active = [
            (value - end, value - start)
            for start, end in reversed(outputs)
        ]

    if condition is None:
        return active

    comparator, threshold = condition
    if comparator == "<":
        # The active preimage must satisfy input < threshold. The skipped
        # branch has input == output and therefore satisfies input >= threshold.
        active = clip(active, high=threshold - 1)
        skipped = clip(outputs, low=threshold)
    else:
        # Symmetrically, input > threshold is active and input <= threshold
        # skips the instruction.
        active = clip(active, low=threshold + 1)
        skipped = clip(outputs, high=threshold)

    # The two branches can overlap, so normalize their union before reversing
    # the preceding instruction.
    return merge_intervals(active + skipped)


def count_location_ids(lines, target=2026):
    instructions = [parse_instruction(line) for line in lines if line]
    possible_values = [(target, target)]

    for operation, value, condition in reversed(instructions):
        possible_values = previous_values(
            possible_values, operation, value, condition
        )

    return sum(end - start + 1 for start, end in possible_values)


def main():
    lines = Path("input.txt").read_text().splitlines()
    print(count_location_ids(lines))


if __name__ == "__main__":
    main()
