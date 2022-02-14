def game(nums):
    a = []
    sum1 = cnt = 0
    for i in range(len(nums)):
        if i ==0:
            a.append(nums[i])
            cnt += 1
        else: 
            for j in range(cnt):
                if a[j] == nums[i]:
                    sum1 =1
                    break
            if sum1 == 0:
                a.append(nums[i])
                cnt += 1
            else:
                sum1 = 0
    return a
    """unique = []

    for number in numbers:
        if number in unique:
            continue
        else:
            unique.append(number)
    return unique"""
            
    if cnt >= 3:
        return True
    else: return False 


array = list(map(int, input().split()))
print(game(array))