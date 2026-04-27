def create_phone_number(lst: list) -> str:
    nums = list(map(str, lst))
    return f"({''.join(nums[:3])}) {''.join(nums[3:6])}-{''.join(nums[6:10])}"

def duplicate_encode(text: str) -> str:
    lowered = text.lower()
    from collections import Counter
    counts = Counter(lowered)
    return ''.join('(' if counts[ch] == 1 else ')' for ch in lowered)

def is_valid_walk(walk: list) -> bool:
    if len(walk) != 10:
        return False
    x = y = 0
    for d in walk:
        if d == 'n':
            y += 1
        elif d == 's':
            y -= 1
        elif d == 'e':
            x += 1
        elif d == 'w':
            x -= 1
    return x == 0 and y == 0

def move_zeros(lst: list) -> list:
    nonzeros = [x for x in lst if not (x == 0 and not isinstance(x, bool))]
    zeros = [x for x in lst if (x == 0 and not isinstance(x, bool))]
    return nonzeros + zeros

def find_uniq(lst: list):
    from collections import Counter
    counts = Counter(lst)
    for val, cnt in counts.items():
        if cnt == 1:
            return val
    return None
