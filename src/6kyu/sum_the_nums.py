# https://www.codewars.com/kata/60d2325592157c0019ee78ed

def Z(N):
    t = 0
    running_total = 0
    for i in range(1, N+1):
        t = (t + i)
        running_total += t
    return running_total

def S(N):
    t = 0
    range_end = Z(N)
    for i in range(1, range_end + 1):
        t += i
    return t

if __name__ == "__main__":
    tests = [
        (3,55),
        (5, 630),
        (100, 14740530850)
    ]

    for test in tests:
        input, answer = test
        out = S(input)
        print(f"Summing sums of input '{input}'")
        if out == answer:
            print(f"Passed => Expected '{answer}' and got '{out}'")
        else:
            print(f"Failed => Expected '{answer}' and got '{out}'")