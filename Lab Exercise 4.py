number = int(input("Enter a number: "))

print(f"\nMultiplication Table for {number}:\n")
for i in range(1, 13):
    result = number * i
    print(f"{number} x {i} = {result}")