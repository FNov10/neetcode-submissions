class Solution:

    def encode(self, strs: List[str]) -> str:
        sep = 'é'
        encoding_str =  ""
        for i in strs:
           encoding_str += i+sep
        return encoding_str

    def decode(self, s: str) -> List[str]:
        return s.split('é')[:-1]


    def is_string_a_number(self, s: str) -> bool:
        try:
            int(s)
            return True
        except Exception:
            return False


