class Solution:

    def encode(self, strs: List[str]) -> str:
        answer = ""
        for string in strs:
            answer+= f'{string}é'
        return answer

    def decode(self, s: str) -> List[str]:
        return s.split('é')[:-1]


