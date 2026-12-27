class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        breaker = "|#|"
        for i in strs:
            encoded_str += i + breaker
        return encoded_str
    def decode(self, s: str) -> List[str]:
        m = len(s)
        decoded_strs = []
        # for i in range(1, m-2, 1):
        #     if s[i-1:i+2] = "|#|":
        while s != "":
            for i in range(1, m):
                if s[i-1:i+2] == "|#|":
                    decoded_strs.append(s[:i-1])
                    s = s[i+2:]
                    break
        
        return decoded_strs