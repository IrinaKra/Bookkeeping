def get_triangle(rows: int) -> list[list[int]]:
    triangle = []
    current_row = [1]
    for i in range(rows):
        triangle.append(current_row)
        print(current_row)
        middle = [a + b for a, b in zip(current_row, current_row[1:])]
        current_row = [1] + middle + [1]
    return triangle

get_triangle(5)

def print_triangle_centered(rows: int) -> list[list[int]]:
    triangle = []
    for i in range(rows):
        row = [1] * (i + 1)
        for j in range(1, i):
            row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]
        triangle.append(row)
    last_line = " ".join(str(i) for i in triangle[-1])
    max_width = len(last_line)
    for row in triangle:
        line = " ".join(str(i) for i in row)
        print(line.center(max_width))

rows = int(input("Input the rows number: "))
print_triangle_centered(rows)