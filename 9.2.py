def anagram(word1, word2):
    word1 = list(word1.lower())
    word2 = list(word2.lower())
    for letter in word2:
        if letter not in word1:
            return False
    return True

##print(anagram("stop", "tops"))
def anagramlist(file):
    count = 0
    with open(file, "r") as f:
        for word in f:
            if anagram(word, "takes"):
                count += 1
                print(word)
                