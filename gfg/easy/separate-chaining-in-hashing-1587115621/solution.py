
class Solution:
    def separateChaining(self, arr, m):
        hash_table = [[] for _ in range(m)]

        for num in arr:
            index = num % m
            hash_table[index].append(num)

        return hash_table
