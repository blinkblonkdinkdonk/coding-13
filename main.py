n = int(input("Enter a number: "))

odd_numbers=[i for i in range(n) if i % 2 != 0]
even_numbers=[i for i in range(n) if i % 2 == 0]

print(odd_numbers)
print(even_numbers)