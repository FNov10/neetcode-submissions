class Solution:

    def encode(self, strs: List[str]) -> str:
        answer = ""
        for string in strs:
            answer = answer + str(len(string)) + '#' + string
        return answer

    def decode(self, s: str) -> List[str]:
        final, index = [], 0
        while index<len(s):
            j = index
            while s[j] != '#':
                j+=1
            length = int(s[index:j])
            final.append(s[j+1:j+1+length])
            index = j+1+length
        return final
            


    def is_string_a_number(self, s: str) -> bool:
        try:
            int(s)
            return True
        except Exception:
            return False


