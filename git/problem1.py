def check_anagram(word1: str, word2: str) -> bool:
    word1 = list(word1)
    word2 = list(word2)
    word1 = sorted(word1)
    word2 = sorted(word2)
    if len(word1) == len(word2):
        
        for i in word1:
            if i in word2:
                pass
            else:
                return False
        else:
            return True
    else:
        return False
word1 = input("word1: ")
word2 = input("word2: ")
print(check_anagram(word1, word2))
