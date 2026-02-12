nums = [0, 1, 0, 3, 12]




def zero_left(nums):

    first = 0

    for second in range(len(nums)):
        if nums[second] == 0:
            pass
        else:
            nums[first] = nums[second]
            first += 1
    
    for num in range(first, len(nums)):
        nums[num] = 0
    return nums
    

print(zero_left(nums))



            


         

