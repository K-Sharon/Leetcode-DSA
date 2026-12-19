class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        w=""
        for i in words:
            w+=i
            if w==s:
                return True
            if not s.startswith(w):
                return False
        return False