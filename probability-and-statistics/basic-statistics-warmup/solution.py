import collections

N = int(input())
X = list(map(int, input().split()))

total = 0
for i in range(N):
    total += X[i]

print(round(total/N, 1))

X.sort()
if(N%2 == 1):
    print(X[N//2])
else:
    median = (X[N//2 -1] + X[N//2])/2
    print(median)

freq = collections.Counter(X)
mode = min([k for k, v in freq.items() if v == max(freq.values())])
print(mode)