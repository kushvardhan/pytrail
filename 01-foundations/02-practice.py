# # Q1. Check whether a number is positive, negative, or zero

# def numDetector(num):
#     if num < 0:
#         return "negative"
#     elif num > 0:
#         return "positive"
#     else:
#         return "zero"


# print(numDetector(1))
# print(numDetector(1282.99292))
# print(numDetector(-0))
# print(numDetector(-22))


# # Q2. Find the largest of three numbers without using max()

# def largest(a, b, c):
#     if a == b and b == c:
#         return "All numbers are equal"
#     elif a >= b and a >= c:
#         return f"{a} is the largest"
#     elif b >= a and b >= c:
#         return f"{b} is the largest"
#     else:
#         return f"{c} is the largest"


# print(largest(1, 1, 1))
# print(largest(1, 3, 4))
# print(largest(92, 8, 0))
# print(largest(-1, -19, 0))
# print(largest(193, 92, 0))
# print(largest(5, 5, 3))


# # Q3. Check whether a year is a leap year

# def isLeap(year):
#     if year % 400 == 0:
#         return "Leap Year"
#     elif year % 100 == 0:
#         return "Not a Leap Year"
#     elif year % 4 == 0:
#         return "Leap Year"
#     else:
#         return "Not a Leap Year"


# print(isLeap(2027))
# print(isLeap(2004))
# print(isLeap(0))
# print(isLeap(1900))
# print(isLeap(2000))



# # Q4. Create a grading system based on marks:

# # Marks

# # Grade

# # 90–100

# # A

# # 80–89

# # B

# # 70–79

# # C

# # 60–69

# # D

# # Below 60

# # F

# # Also handle invalid marks.

# marks = float(input("Enter marks: "))

# if marks < 0 or marks > 100:
#     print("Invalid marks!")
# elif marks >= 90:
#     print("Grade: A")
# elif marks >= 80:
#     print("Grade: B")
# elif marks >= 70:
#     print("Grade: C")
# elif marks >= 60:
#     print("Grade: D")
# else:
#     print("Grade: F")   

# # Q5. Write a program that accepts three sides of a triangle and determines whether the triangle is:

# # Equilateral

# # Isosceles

# # Scalene

# # Invalid triangle

# a = float(input("Side 1: "))
# b = float(input("Side 2: "))
# c = float(input("Side 3: "))

# if a <= 0 or b <= 0 or c <= 0:
#     print("Invalid triangle")
# elif a + b > c and a + c > b and b + c > a:
#     if a == b == c:
#         print("Equilateral")
#     elif a == b or b == c or a == c:
#         print("Isosceles")
#     else:
#         print("Scalene")
# else:
#     print("Invalid triangle")   



# # Topic 4: Loops & Iteration
# # Medium → Hard
# # Q1. Print all numbers from 1 to 100 that are divisible by both 3 and 5.


# def print1to100():
#     for i in range(100):
#         if i % 3 == 0 and i % 5 == 0:
#             print(f"{i} is divisible by either 3 or 5")

# print1to100();


# # Q2. Write a program to calculate the factorial of a number using a loop.
# def factorial(num):
#     i = num
#     fact = 1
#     while i > 0:
#         fact *= i
#         i -= 1     
#     print(fact)

# factorial(5)       

# # Example: 5! = 120

# # Q3. Write a program to reverse an integer without converting it into a string.

# # Example: 12345 → 54321

# def revInt(num):
#     rev = 0
#     while num > 0:
#         rem = num % 10
#         rev = rev * 10 + rem  
#         num = num // 10
#     print(rev)

# revInt(123)  
    

# # Q4. Write a program to check whether a number is prime using a loop.

# def isPrime(num):
#     i = 2
#     while i <= num // 2:
#         if num % i == 0:
#             return "not prime"      
#     return f"{num} is prime"     

# print(isPrime(17))  
# print(isPrime(60))    



# # Q5. Write a program to print the following pattern:


# # text
# # 1
# # 12
# # 123
# # 1234
# # 12345
# # Topic 5: Type Conversion
# # Medium → Hard
# # Q1. Predict the output:

# def pattern(num):
#     for i in range(1, num + 1):
#         for j in range(1, i + 1):
#             print(j, end="")
#         print()

# pattern(5)   

# # python
# # a = "10"
# # b = "20"

# # print(a + b)  #1020
# # print(int(a) + int(b)) #30


# # Q2. What will happen?


# # python
# # x = "10.5"

# # print(int(x)) #10
# # Explain why.

# # Q3. Write a program that accepts a floating-point number and converts it into:

# # Integer

# # String

# # Boolean

# # Print the resulting values and their types.

# # Q4. Predict the output:


# # python
# # print(bool(0))
# # print(bool(1))
# # print(bool(""))
# # print(bool("False"))
# # print(bool([]))
# # print(bool([0]))
# # Q5. Write a program that accepts a number in string format, converts it into an integer, and checks whether it is even or odd. Handle invalid input.

# # Topic 6: Python Strings
# # Medium → Hard
# # Q1. Predict the output:


# # python
# # text = "Python Programming"

# # print(text[0:6])
# # print(text[-11:])
# # print(text[::-1])
# # Q2. Write a program to count the number of vowels in a given string.

# # Q3. Write a program to check whether a string is a palindrome.

# # Example:

# # madam → Palindrome

# # hello → Not palindrome

# def isPalindrome(str):
#     for i in range((len(str)//2)):
#         if str[i]!=str[len(str)-1-i]:
#             return "not palindrome"
#     return "palindrome"

# print(isPalindrome("madam"));
# print(isPalindrome("hello"));


# # Q4. Write a program to find the frequency of every character in a string.

# # Example:


# # text
# # Input: banana

# # Output:
# # b: 1
# # a: 3
# # n: 2

# text = input("Enter a string: ")

# frequency = {}

# for char in text:
#     if char in frequency:
#         frequency[char] += 1
#     else:
#         frequency[char] = 1

# for char, count in frequency.items():
#     print(char, ":", count)



# # Q5. Write a program to find the second most frequent character in a string. Handle ties and cases where there aren't at least two distinct characters.

# text = input("Enter a string: ")

# frequency = {}

# for char in text:
#     frequency[char] = frequency.get(char, 0) + 1

# if len(frequency) < 2:
#     print("Second most frequent character does not exist.")
# else:
#     sorted_chars = sorted(
#         frequency.items(),
#         key=lambda x: x[1],
#         reverse=True
#     )

#     second_frequency = sorted_chars[1][1]

#     print("Second most frequent character(s):")

#     for char, count in sorted_chars:
#         if count == second_frequency:
#             print(char, ":", count)

# # Topic 7: Lists, Tuples, Sets & Dictionaries
# # Medium → Hard
# # Q1. Predict the output:


# # python
# # numbers = [10, 20, 30, 40, 50]

# # numbers[1:4] = [99, 88]

# # print(numbers)
# [10, 99, 88, 50]

# # Q2. Write a program to remove duplicate elements from a list while preserving the original order.

# # Example:

# numbers = [1, 2, 2, 3, 4, 3, 5]

# unique = []

# for num in numbers:
#     if num not in unique:
#         unique.append(num)

# print(unique)

# # python
# # [1, 2, 2, 3, 4, 3, 5]
# # Q3. Given two lists, find the common elements without using sets.



# # python
# # a = [1, 2, 3, 4, 5]
# # b = [3, 4, 5, 6, 7]
# # Q4. Write a program that counts the frequency of each element in a list using a dictionary.

# # Q5. Given a dictionary containing student names and marks, find:

# # Student with the highest marks.

# # Student with the lowest marks.

# # Average marks.

# # Students scoring above the average.

# students = {
#     "Rahul": 85,
#     "Priya": 92,
#     "Aman": 76,
#     "Sneha": 95,
#     "Karan": 68
# }

# # Highest marks
# highest = max(students, key=students.get)

# print("Student with highest marks:")
# print(highest, ":", students[highest])

# # Lowest marks
# lowest = min(students, key=students.get)

# print("\nStudent with lowest marks:")
# print(lowest, ":", students[lowest])

# # Average marks
# average = sum(students.values()) / len(students)

# print("\nAverage marks:", average)

# # Students scoring above average
# print("\nStudents scoring above average:")

# for name, marks in students.items():
#     if marks > average:
#         print(name, ":", marks)


#fibonnaci series: [0,1,1,2,3,5,8]:
def fibonacci(num):
    a, b = 0, 1
    for i in range(num):
        print(a, end=" ")
        a, b = b, a + b

fibonacci(10)   