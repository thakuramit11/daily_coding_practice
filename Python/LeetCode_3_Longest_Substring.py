#Leetcoe-3 
#Longest Substring Without Repeating Characters-using sliding window
s = "acbcabcbb"
freq = {}
for i in range(len(s)):
    if s[i] in freq:
        te = int(i-freq.get(s[i]))
        if te>freq.get(s[i]):
            freq[s[i]] = te
    else:
        freq[s[i]] = i
print(freq)
longest = 0
for i in freq.values():        
    if i>longest:
        longest=i

print(longest)
