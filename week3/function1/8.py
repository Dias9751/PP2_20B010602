def spy_game(nums):
    cnt = 0
    for i in range(len(nums)-1, -1, -1):
        if cnt ==0 and nums[i] == 7:
            cnt = 1
        elif cnt > 0 and nums[i] == 0:
            cnt += 1
            
    if cnt >= 3:
        return True
    else: return False 


array = list(map(int, input().split()))
print(spy_game(array))