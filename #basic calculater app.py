#basic calculater app
operation = []
def math_operation():
    operation = input("Enter operation:")
    operation.append(operation)
    print("Operation added:")

def add():
    if operation:
        print("Operation:")
        for i,operation in (operation,1):
            print(f"{i}.{operation}")
    else:
        print("No Operation!")

def sub():
    add()
    try:
        operation.num = int(input("Enter number to subtract:"))
        operation.pop(operation_num - 1)
        print("Operation subtract!")
    except (ValueError , IndexError):
        print("Invalid Input!")

while True:
    print("\n1.Addition")
    print("2.subtract")
    print("3.Multyply")
    print("4.Division")
    if operation =='1':
        add()
    elif operation =='2':
        sub()
    elif operation =='3':
        mul()
    elif operation =='4':
        div()
        break
    else:
        print("Invalid Choice!")
        print("Enter the two number=")

num1=15
num2=24
print("num1+num2=")
print("num1-num2=")
print("num1*num2=")
print("num1/num2=")