def has_33(nums):
    for i in range(len(nums)-1, -1, -1):
        if i> 0 and nums[i] == 3 and nums[i-1] == 3:
            return True
    return False

array = list(map(int, input().split()))
print(has_33(array))