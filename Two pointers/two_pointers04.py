height = [1,8,6,2,5,4,8,3,7]



def max_area_func(height):
    left = 0
    right = len(height) - 1
    max_area = None

    while left < right:
        area = min(height[left], height[right]) * (right - left)
        if max_area is None:
            max_area = area
        else:
            if max_area < area:
                max_area = area
        if height[left] < height[right]:
            left += 1
        elif height[left] > height[right]:
            right -= 1
        else:
            left += 1
    return max_area


print(max_area_func(height))


