'''Leet 2149 rearrange array element by sign -using two pointer'''

nums = [5,10,-3,-1,-10,6]
res = [0]*len(nums)
i = 0
j = 1
for val in nums:
    if val>0:
        res[i]=val
        i+=2
    else:
        res[j]=val
        j+=2
print(res)                