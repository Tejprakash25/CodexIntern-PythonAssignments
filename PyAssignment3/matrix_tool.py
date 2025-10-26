import numpy as np

def input_matrix(prompt):
    print(f"Enter {prompt} (each row on a new line, elements space-separated):")
    rows = []
    while True:
        line = input()
        if not line:
            break
        row = [float(x) for x in line.strip().split()]
        rows.append(row)
    return np.array(rows)

def print_matrix(label, mat):
    print(f"{label}:")
    print(mat)
    print()

def main():
    print("MATRIX OPERATIONS TOOL (Addition, Subtraction)")
    print("-" * 40)
    print("Instructions: Enter each matrix. Type Enter on an empty line to finish the matrix.")

    mat1 = input_matrix("Matrix 1")
    print_matrix("Matrix 1", mat1)

    mat2 = input_matrix("Matrix 2")
    print_matrix("Matrix 2", mat2)

    if mat1.shape != mat2.shape:
        print("Error: Matrices must be of the same shape for addition or subtraction.")
        return

    print("Choose operation: + for Add, - for Subtract")
    op = input("Operation (+ or -): ").strip()

    if op == '+':
        result = mat1 + mat2
        print_matrix("Result (Addition)", result)
    elif op == '-':
        result = mat1 - mat2
        print_matrix("Result (Subtraction)", result)
    else:
        print("Invalid operation selected.")

if __name__ == '__main__':
    main()