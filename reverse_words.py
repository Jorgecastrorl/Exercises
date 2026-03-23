def reverse_words(text):
    words = text.split(" ")
    spaces_positions = [i for i, c in enumerate(text) if c == " "]

    reverse_words_list = []
    current_pos = 0

    for i, word in enumerate(words):
        reversed_word = word[::-1]
        reverse_words_list.append(reversed_word)
        current_pos += len(word)

        if current_pos in spaces_positions:
            reverse_words_list.append(" ")

        current_pos += 1

    return "".join(reverse_words_list)


print(reverse_words("The quick brown fox jumps over the lazy dog."))
print(reverse_words("apple"))
