class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            encoded += f"{len(s)}#{s}"
        return encoded

    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0

        while i < len(s):
            # get the character count
            count = ""
            while s[i] != "#":
                count += s[i]
                i += 1

            # increment i by 1 to move to word
            i += 1

            # get the word
            decoded.append(s[i: i+int(count)])
            i += int(count)

        return decoded

            
            



            
