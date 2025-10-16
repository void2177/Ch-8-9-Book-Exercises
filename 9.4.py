def reversesentence(norm):
    words = norm.split()
    words.reverse()
    sentence = " ".join(words).lower()
    sentence = sentence.capitalize()
    print(sentence)
    return

reversesentence("Reverse this sentence")