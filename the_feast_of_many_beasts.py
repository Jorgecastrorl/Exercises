def feast(beast, dish):
    first_letter = beast[0] == dish[0]
    last_letter = beast[-1] == dish[-1]

    return first_letter and last_letter


print(feast("great blue heron", "garlic naan"))
