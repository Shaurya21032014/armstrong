# armstrong_list.py
# Lists all Armstrong numbers from 0 up to a given upper bound (inclusive)

def is_armstrong(num: int) -> bool:
    if num < 0:
        return False
    digits = list(map(int, str(num)))
    n = len(digits)
    return sum(d ** n for d in digits) == num

def armstrong_in_range(upper: int):
    result = []
    for x in range(max(0, upper + 1)):
        if is_armstrong(x):
            result.append(x)
    return result

def main():
    s = input("List Armstrong numbers up to (inclusive): ").strip()
    if not s.isdigit():
        print("Please enter a valid non-negative integer.")
        return
    upper = int(s)
    armstrongs = armstrong_in_range(upper)
    print(f"Armstrong numbers between 0 and {upper}:")
    print(armstrongs)

if __name__ == "__main__":
    main()


