forbiddenletters = ["S", "P", "A", "D", "C", "L", "R", "K"]
wrongeposition = [2,3,4]

def check_word(word):
    if len(word) != 5:
        return False
    for letter in word:
        if letter in forbiddenletters:
            print(f"Cannot use {letter} in word!")
            return False
    for position in wrongeposition:
        if word[position] == "E" or word[position] == "e":
            return False
    if word[4] != "m" and word[4] != "M":
        return False
    return True

print(check_word("Mmmmm"))
