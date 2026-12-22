from test_framework import generic_test

# 6 - 110; 2 % 2 = 1
# Parity tells whether the number of bits is even(0) or odd(1)

def parity_base(x: int) -> int:
    count = 0
    while x:
        count += (x & 1)
        x >>= 1
    return count & 1

def parity_recursive(x: int) -> int:
    if x == 0:
        return 0
    return (parity_recursive(x >> 1) + x & 1) & 1

def parity_still_looping(x: int) -> int:
    res = 0
    while x:
        res ^= (x & 1)
        x >>= 1
    return res

# Kernighan's algorithm
def parity(x: int) -> int:
    res = 0
    while x:
        res ^= 1
        x &= (x - 1)
    return res
    

if __name__ == '__main__':
    exit(generic_test.generic_test_main('parity.py', 'parity.tsv', parity))
