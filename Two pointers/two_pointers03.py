nums = [1, 1, 2, 2, 3, 4, 4, 5]

target = 2


def onli_uniq_pair(nums, target):

    left = 0
    right = len(nums) - 1

    target_list = []

    while left < right:
        if (nums[left] + nums[right]) < target:
            left += 1
            while nums[left] == nums[left - 1]:
                left += 1
        elif (nums[right] + nums[left]) > target:
            right -= 1
            while nums[right] == nums[right + 1]:
                right -= 1
        else: #(nums[right] + nums[left]) == target:
            target_list.append((nums[left], nums[right]))
            if left == right:
                return target_list
            left += 1
            right -= 1
            while nums[left] == nums[left-1]:
                left += 1
            while nums[right] == nums[right+1]:
                right -= 1


    
    return target_list


        

print(onli_uniq_pair(nums, target))
