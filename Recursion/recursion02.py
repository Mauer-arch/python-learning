nums = [3, 5, 7, 9]


def recursive_len(nums):


    if nums:
        return 1 + recursive_len(nums[1:])
    else:
        return 0
    

print(recursive_len(nums))
    


    




