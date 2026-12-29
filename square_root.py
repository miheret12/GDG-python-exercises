def integer_sqrt(number):
    if number < 0:
        return "Invalid input"

    if number < 2:
        return number

    low = 1
    high = number

    while low <= high:
        mid = (low + high) // 2

        if mid * mid == number:
            return mid

        elif mid * mid < number:
            low = mid + 1

        else:
            high = mid - 1

    return high


number = int(input("Enter a non-negative integer: "))

print(integer_sqrt(number))
