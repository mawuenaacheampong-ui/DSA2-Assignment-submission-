def follow_instructions(instructions: list[str]) -> list[int]:
    def step(i):
        if i < 0 or i >= len(instructions):
            return []
        colour = instructions[i]
        if colour == "blue":
            next_blue = None
            for j in range(i + 1, len(instructions)):
                if instructions[j] == "blue":
                    next_blue = j
                    break
            if next_blue is None:
                return [i]
            next_index = next_blue + 1
        elif colour == "red":
            next_index = 2 * i + 1
        else:
            next_index = i + 1
        return [i] + step(next_index)

    return step(0)


def main():
    tests = [
        ["blue", "green", "red", "blue", "green", "red"],
        ["green", "red", "blue", "green", "blue", "green", "red", "green"],
        ["red", "green", "green", "blue", "red", "blue", "green", "red"],
        ["blue", "red", "green"],
        [],
    ]
    for test in tests:
        print(test)
        print("  visited indexes:", follow_instructions(test))


if __name__ == "__main__":
    main()
