from test_framework import generic_test

# 5 - 101

# 5 = 2 x 2 + 1
# 2 = 2 x 1 + 0
# 1 = 2 x 0 + 1

# 6 - 110

# 6 = 2 x 3 + 0
# 3 = 2 x 1 + 1
# 1 = 2 x 0 + 1

# ∑ (b x 2 ^ m)

# Integer division by 2(// 2) is the same as the result of a bit right-shift(>>).
# // 2 == >>
# Remainder of division by 2(% 2) is the same as the result of "ANDing" with 1 (&1)
# % 2 == &1

def count_bits_base(x: int) -> int:
    if x == 0:
        return 0
    return count_bits_base(x // 2) + x % 2

def count_bits_recursive(x: int) -> int:
    if x == 0:
        return 0
    return count_bits_recursive(x >> 1) + x % 2

def count_bits_mod(x: int) -> int:
    bits = 0
    while x:
        bits += x % 2
        x = x >> 1
    return bits

def count_bits(x: int) -> int:
    bits = 0
    while x:
       bits += x & 1 
       x >>= 1
    return bits



if __name__ == '__main__':
    exit(
        generic_test.generic_test_main('count_bits.py', 'count_bits.tsv',
                                       count_bits))
