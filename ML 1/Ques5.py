def cal():
    numbers=[]
    n=int(input("Enter numbers: "))

    print("Enter numbers:")
    numbers=list(map(int,input().split()))
        
    total=0
    for i in numbers:
        total+=i
    mean=total/n
    numbers.sort()
    if n%2 == 0:
        med=(numbers[n//2-1]+numbers[n//2])/2
    else:
        med=numbers[n//2]
        
    mode=numbers[0]
    max=0
    for i in numbers:
        c=numbers.count(i)
        if c>max:
            max=c
            mode=i

    print("Mean =", mean)
    print("Median =", med)
    print("Mode =", mode)


def main():
    cal()
main()