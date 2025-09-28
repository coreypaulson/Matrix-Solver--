# matrix_calc.py

def get_matrix(name):
    rows = int(input(f"\nHow many rows in Matrix {name}? "))
    cols = int(input(f"How many columns in Matrix {name}? "))

    matrix = []
    for r in range(rows):
        row = []
        for c in range(cols):
            while True:  # keep asking until valid number
                raw = input(f"Enter value for Matrix {name}, row {r+1}, col {c+1}: ")
                try:
                    number = float(raw)   # allows ints AND decimals
                    row.append(number)
                    break
                except ValueError:
                    print("❌ Invalid input. Please enter a number (e.g., -2, 0, 3.5).")
        matrix.append(row)

    return matrix


def multiply_matrices(A, B):
    rows_A, cols_A = len(A), len(A[0])
    rows_B, cols_B = len(B), len(B[0])

    if cols_A != rows_B:
        raise ValueError("❌ Cannot multiply: columns of A must equal rows of B")

    result = [[0 for _ in range(cols_B)] for _ in range(rows_A)]

    for i in range(rows_A):
        for j in range(cols_B):
            for k in range(cols_A):
                result[i][j] += A[i][k] * B[k][j]

    return result


def same_shape(A, B):
    """Return True if A and B have exactly the same dimensions."""
    return len(A) == len(B) and len(A[0]) == len(B[0])


def add_subtract_matrices(A, B, op):
    """
    op: '+' for addition, '-' for subtraction.
    Requires A and B to have the same shape.
    """
    if not same_shape(A, B):
        raise ValueError("❌ For addition/subtraction, A and B must have the same size (rows and columns).")

    rows, cols = len(A), len(A[0])
    result = [[0 for _ in range(cols)] for _ in range(rows)]

    for i in range(rows):
        for j in range(cols):
            if op == '+':
                result[i][j] = A[i][j] + B[i][j]
            elif op == '-':
                result[i][j] = A[i][j] - B[i][j]
            else:
                raise ValueError("Unknown operation. Use '+' or '-'.")

    return result


# === Main Program ===
A = get_matrix("A")
B = get_matrix("B")

print("\nMatrix A:")
for row in A:
    print(row)

print("\nMatrix B:")
for row in B:
    print(row)

while True:
    print("\nChoose an operation:")
    print("  1) Multiply (A × B)")
    print("  2) Add      (A + B)")
    print("  3) Subtract (A - B)")
    choice = input("Enter 1, 2, or 3: ").strip()

    if choice in ('1', '2', '3'):
        break  # valid, exit loop
    else:
        print("❌ Invalid choice. Please enter 1, 2, or 3.")

try:
    if choice == '1':
        C = multiply_matrices(A, B)
        print("\nResult of A × B:")
    elif choice == '2':
        C = add_subtract_matrices(A, B, '+')
        print("\nResult of A + B:")
    elif choice == '3':
        C = add_subtract_matrices(A, B, '-')
        print("\nResult of A - B:")
    for row in C:
        print(row)

except ValueError as e:
    print(e)
