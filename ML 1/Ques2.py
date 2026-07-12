def multiply(A,B):
    if len(A[0])!=len(B):
        print("Matrix multiplication not possible")
        return

    result=[]

    for i in range(len(A)):
        row=[]
        for j in range(len(B[0])):
            s=0
            for k in range(len(B)):
                s+=A[i][k]*B[k][j]
            row.append(s)
        result.append(row)

    print("Result Matrix:")
    for row in result:
        print(row)


def main():
    r1=int(input("Rows A: "))
    c1=int(input("Columns A: "))
    print("Enter Matrix A:")
    A=[list(map(int,input().split())) for i in range(r1)]

    r2=int(input("Rows B: "))
    c2=int(input("Columns B: "))
    print("Enter Matrix B:")
    B=[list(map(int,input().split())) for i in range(r2)]

    multiply(A,B)
main()