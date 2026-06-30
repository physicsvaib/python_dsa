def factorial(n):
    """Calculates the factorial of a non-negative integer n."""
    mul = 1

    if n <0:
        raise ValueError("Factorial is only defined for non-negative integers.")


    if n < 2:
        return mul


    for i in range(2,n+1):
        mul *= i
    return mul


def main():
    print("Hello from python!")


if __name__ == "__main__":
    main()

