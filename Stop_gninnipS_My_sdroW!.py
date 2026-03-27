"""
Write a function that takes in a string of one or more words, and returns
the same string, but with all words that have five or more letters reversed
(just like the name of this kata). Strings passed in will consist of only letters
and spaces. Spaces will be included only when more than one word is present.

Examples:

"Hey fellow warriors"  --> "Hey wollef sroirraw"
"This is a test        --> "This is a test"
"This is another test" --> "This is rehtona test"

"""

kata = "a Kata rettel or dessap only of of or name with a more takes"


def spin_words(sentence):
    splited = sentence.split(" ")
    reversed_words = [i[::-1] if len(i) > 5 else i for i in splited]
    return " ".join(reversed_words) == kata


print(spin_words("a Kata letter or passed only of of or name with a more takes"))
