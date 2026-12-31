class Solution:
    def isValid(self, s: str) -> bool:
        valid_pairs = {']':'[','}':'{',')':'('}
        track = []
        for i in s:
            if i not in valid_pairs:
                track.append(i)
            else:
                y = len(track)
                if y == 0:
                    return False
                elif len(track) > 0:
                    j = track.pop()
                    if j != valid_pairs[i]:
                        return False
        if len(track) > 0:
            return False
        return True