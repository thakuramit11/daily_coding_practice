# Leet code 121. Best Time to Buy and Sell Stock

prices = [7,2,1,5,6,4,8]
minPri = prices[0]
maxPro = 0
for p in prices:
    if p<minPri:
        minPri = p
    elif p - minPri > maxPro:
        maxPro = p-minPri    
print(maxPro)