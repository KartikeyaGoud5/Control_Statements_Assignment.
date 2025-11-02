# 1) Check if a number is positive, negative, or zero
def exercise_1_check_number():
    print("\n--- Exercise 1: Positive / Negative / Zero ---")
    num = float(input("Enter a number: "))
    if num > 0:
        print("The number is positive.")
    elif num < 0:
        print("The number is negative.")
    else:
        print("The number is zero.")
# 2) Find the largest of three numbers
def exercise_2_largest_of_three():
    print("\n--- Exercise 2: Largest of Three Numbers ---")
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    c = int(input("Enter third number: "))
    if a >= b and a >= c:
        print("Largest number is:", a)
    elif b >= a and b >= c:
        print("Largest number is:", b)
    else:
        print("Largest number is:", c)
# 3) Print all even numbers from 1 to 20 using a for loop
def exercise_3_print_evens():
    print("\n--- Exercise 3: Even Numbers from 1 to 20 ---")
    for i in range(1, 21):
        if i % 2 == 0:
            print(i)
# 4) Calculate factorial using while loop
def exercise_4_factorial():
    print("\n--- Exercise 4: Factorial (while loop) ---")
    n = int(input("Enter a number: "))
    fact = 1
    i = 1
    while i <= n:
        fact *= i
        i += 1
    print("Factorial of", n, "is", fact)
# 5) Demonstrate break and continue
def exercise_5_break_continue():
    print("\n--- Exercise 5: break and continue demonstration ---")
    for num in range(1, 11):
        if num == 5:
            continue  # skip 5
        if num == 9:
            break     # stop at 9
        print(num)
# 6) Use pass statement
def exercise_6_pass_statement():
    print("\n--- Exercise 6: pass statement demo ---")
    for i in range(1, 6):
        if i == 3:
            pass
        else:
            print("Current number:", i)
# 7) Nested if example
def exercise_7_nested_if():
    print("\n--- Exercise 7: Nested if example ---")
    num = int(input("Enter a number: "))
    if num > 0:
        if num % 2 == 0:
            print("Positive Even Number")
        else:
            print("Positive Odd Number")
    else:
        print("Negative Number")
# 8) Print a simple triangle pattern
def exercise_8_triangle_pattern():
    print("\n--- Exercise 8: Triangle Pattern ---")
    for i in range(1, 6):
        for j in range(1, i + 1):
            print("*", end=" ")
        print()
# 9) Print numbers divisible by both 3 and 5 between 1 and 50
def exercise_9_divisible_by_3_and_5():
    print("\n--- Exercise 9: Numbers divisible by both 3 and 5 (1..50) ---")
    for i in range(1, 51):
        if i % 3 == 0 and i % 5 == 0:
            print(i)
# 10) Find sum of digits of a number
def exercise_10_sum_of_digits():
    print("\n--- Exercise 10: Sum of digits ---")
    num = int(input("Enter a number: "))
    total = 0
    while num > 0:
        digit = num % 10
        total += digit
        num //= 10
    print("Sum of digits:", total)
def main():
    exercise_1_check_number()
    exercise_2_largest_of_three()
    exercise_3_print_evens()
    exercise_4_factorial()
    exercise_5_break_continue()
    exercise_6_pass_statement()
    exercise_7_nested_if()
    exercise_8_triangle_pattern()
    exercise_9_divisible_by_3_and_5()
    exercise_10_sum_of_digits()
if __name__ == "__main__":
    main()
