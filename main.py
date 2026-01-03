class Solution(object):
    def getPermutation(self, n, k):
        n = int(input("Enter n: "))
        k = int(input("Enter k: "))
        
        # Compute n!
        x = 1
        for i in range(1, n+1):
            x *= i
        
        # Compute (n-k)!
        y = n - k
        z = 1
        for j in range(1, y+1):
            z *= j
        
        permutation_count = x // z
        print("Number of permutations:", permutation_count)
