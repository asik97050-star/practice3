
def hello():
    print("Сәлем, Python!")

hello()


def square(number):
    return number * number

print("Санның квадраты:", square(5))


def add(a, b):
    return a + b

print("Қосынды:", add(3, 7))

# Тізімдермен жұмыс

numbers = [12, 45, 7, 89, 23]

print("Тізім:", numbers)
print("Бірінші элемент:", numbers[0])

numbers.append(100)
print("Жаңа тізім:", numbers)

print("Элемент саны:", len(numbers))

# Ең үлкен элементті табу

max_number = numbers[0]

for num in numbers:
    if num > max_number:
        max_number = num

print("Ең үлкен элемент:", max_number)

# Орташа мән есептеу

average = sum(numbers) / len(numbers)
print("Орташа мән:", average)

# Сұрыптау

numbers.sort()
print("Сұрыпталған тізім:", numbers)

# Ең кіші элемент

print("Ең кіші элемент:", min(numbers))