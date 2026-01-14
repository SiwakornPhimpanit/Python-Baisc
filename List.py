numbers = [1, 2, 3, 4, 5]

for n in numbers:
    print(n)
squared_numbers = [n**2 for n in numbers]
print(squared_numbers)
even_numbers = [n for n in numbers if n % 2 == 0]
print(even_numbers)
sum_of_numbers = sum(numbers)
print(sum_of_numbers)
max_number = max(numbers)
print(max_number)
min_number = min(numbers)
print(min_number)
average = sum_of_numbers / len(numbers)
print(average)
print(average)
reversed_numbers = list(reversed(numbers))
print(reversed_numbers)
sorted_numbers = sorted(numbers, reverse=True)
print(sorted_numbers)
print(average)
unique_numbers = list(set(numbers))