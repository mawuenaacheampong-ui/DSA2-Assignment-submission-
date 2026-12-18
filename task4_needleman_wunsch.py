MATCH = 1
MISMATCH = -1
GAP = -2

SEQ1 = "ATTACACG"
SEQ2 = "CACAGAGT"


def build_matrix(a, b, match, mismatch, gap):
    rows, cols = len(a) + 1, len(b) + 1
    matrix = [[0] * cols for _ in range(rows)]
    for i in range(1, rows):
        matrix[i][0] = i * gap
    for j in range(1, cols):
        matrix[0][j] = j * gap
    for i in range(1, rows):
        for j in range(1, cols):
            diagonal = matrix[i - 1][j - 1] + (match if a[i - 1] == b[j - 1] else mismatch)
            up = matrix[i - 1][j] + gap
            left = matrix[i][j - 1] + gap
            matrix[i][j] = max(diagonal, up, left)
    return matrix


def all_alignments(a, b, matrix, match, mismatch, gap):
    results = []

    def trace(i, j, top, bottom):
        if i == 0 and j == 0:
            results.append((top[::-1], bottom[::-1]))
            return
        if i > 0 and j > 0:
            score = match if a[i - 1] == b[j - 1] else mismatch
            if matrix[i][j] == matrix[i - 1][j - 1] + score:
                trace(i - 1, j - 1, top + a[i - 1], bottom + b[j - 1])
        if i > 0 and matrix[i][j] == matrix[i - 1][j] + gap:
            trace(i - 1, j, top + a[i - 1], bottom + "-")
        if j > 0 and matrix[i][j] == matrix[i][j - 1] + gap:
            trace(i, j - 1, top + "-", bottom + b[j - 1])

    trace(len(a), len(b), "", "")
    return results


def print_matrix(a, b, matrix):
    print("        -  " + "  ".join(f"{ch:>2}" for ch in b))
    labels = "-" + a
    for i, row in enumerate(matrix):
        print(f"  {labels[i]}  " + "  ".join(f"{v:>2}" for v in row))


def run(match, mismatch, gap):
    print(f"\nScoring: match {match:+d}, mismatch {mismatch:+d}, gap {gap:+d}")
    matrix = build_matrix(SEQ1, SEQ2, match, mismatch, gap)
    print_matrix(SEQ1, SEQ2, matrix)
    print("Optimal score:", matrix[-1][-1])
    for top, bottom in all_alignments(SEQ1, SEQ2, matrix, match, mismatch, gap):
        marks = "".join("|" if x == y else " " for x, y in zip(top, bottom))
        print("  " + top + "\n  " + marks + "\n  " + bottom + "\n")


def main():
    import sys
    if len(sys.argv) == 4:
        run(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
    else:
        run(MATCH, MISMATCH, GAP)


if __name__ == "__main__":
    main()
