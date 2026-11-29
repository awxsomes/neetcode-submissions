class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for i in strs:
            res += f"{len(i)}@{i}"
        return res
    def decode(self, s: str) -> List[str]:
        res = []
        while s:
            at_idx = s.find("@")
            length = int(s[:at_idx])
            
            start = at_idx + 1
            end = start + length
            res.append(s[start:end])
            
            s = s[end:]
            
        return res