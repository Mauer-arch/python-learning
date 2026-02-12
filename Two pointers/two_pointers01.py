nums = [1, 2, 3, 4, 6]

def find_sum_num(nums, target):
    first_num = 0
    second_num = (len(nums) - 1) #4
    all_posobilites = True

    while sum(first_num, second_num) != target or second_num < 0 or first_num > 4:
        if sum(first_num, second_num) < target:
            first_num += 1
        elif sum(first_num, second_num) > target:
            second_num -= 1
        
        return f"({first_num}, {second_num})"
    
print(find_sum_num(nums, 7))