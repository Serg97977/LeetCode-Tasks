class Solution(object):
    def longestPalindrome(self, word:str) -> str:
        """
        :type s: str
        :rtype: str
        """

        symbols = []                #      ['b', 'a', 'b', 'a', 'o']
                                    #        0    1    2    3    4
        palindromes = []



        for i in word:
            symbols.append(i)

        for i in range(len(symbols) + 1):
            for y in range(len(symbols) + 1):
                if symbols[i:y] == symbols[i:y][::-1]:
                    palindromes.append(symbols[i:y])


        deleting_empty_lists = list(filter(None, palindromes))
        finished_palindromes = list(filter(lambda x: len(x) > 1, deleting_empty_lists))

        for i in finished_palindromes:
            final_result =  ''.join(i)
            print(final_result)




s = Solution()
print(s.longestPalindrome('cbbd'))
print(s.longestPalindrome('abbad'))

#########################################   COMPLETED   ###########################################################



