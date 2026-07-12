def t(matrix):
    print("Transpose:")
    for j in range(len(matrix[0])):
        for i in range(len(matrix)):
            print(matrix[i][j],end=" ")
        print()


def main():
    r=int(input("Enter number of rows: "))
    c=int(input("Enter number of columns: "))
    print("Enter the matrix:")
    matrix=[list(map(int,input().split())) for i in range(r)]
    t(matrix)
main()