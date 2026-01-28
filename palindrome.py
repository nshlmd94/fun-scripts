x = int(input("Enter number: "))
temp = x
y = 0

length = len(str(temp)) - 1

while x > 0:
    y = (y * 10)+ (x % 10)
    x = x // 10
    
if y == temp:
    print("true")
else:
    print("false")