def common(l1,l2):
    c=0

    for i in l1:
        if i in l2:
            c+=1
    print("Common elements =",c)


def main():
    l1=list(map(int,input("Enter first list: ").split()))
    l2=list(map(int,input("Enter second list: ").split()))

    common(l1,l2)
main()