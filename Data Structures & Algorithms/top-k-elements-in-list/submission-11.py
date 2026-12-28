from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)

        return sorted(counts, key=counts.get, reverse=True)[:k]



        # freqs = [[] for _ in range(len(nums))]
        # # print(counts)
        # for i in counts:
        #     freqs[counts[i] - 1].append(i)
        
        # ans = []
        # count = 0
        # for i in range(len(freqs) - 1, -1, -1):
        #     for val in freqs[i]:
        #         if count == k:
        #             return ans
        #         ans.append(val)
        #         count += 1
        
        # return ans




        
