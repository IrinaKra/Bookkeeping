def find_sum(target: int, li: list[int]) -> tuple[int, int]:
    # time complexity O(n^2) & space complexity O(1)
    for i in range(len(li)):
        for y in range(i+1, len(li)):
            if li[i] + li[y] == target:
                return i, y
 
print(find_sum(5, [1, 2, 3, 4, 5]))

def find_sum_fast(target: int, li: list[int]) -> tuple[int, int]:
    # time complexity O(n) & space complexity O(n)
    num_dict = {}
    for i, num in enumerate(li):
        value = target - num
        if value in num_dict:
            return [num_dict[value], i]
        num_dict[num] = i
    return []

print(find_sum_fast(5, [1, 2, 3, 4, 5]))