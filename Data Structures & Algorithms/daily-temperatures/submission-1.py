class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        monotonic = []
        length = len(temperatures)
        result = [0]*length
        for i in range(length):
            while monotonic and temperatures[i] > monotonic[-1][1]:
                y = monotonic.pop()
                result[y[0]] = i - y[0]
            monotonic.append([i, temperatures[i]])
        
        return result