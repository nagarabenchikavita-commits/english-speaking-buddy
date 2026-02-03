def grammar_check(sentence):
    mistakes = 0
    corrected = sentence.strip()  # Remove extra spaces

    # 1️⃣ Capital first letter
    if corrected and not corrected[0].isupper():
        corrected = corrected[0].upper() + corrected[1:]
        mistakes += 1

    # 2️⃣ Full stop at end
    if not corrected.endswith('.'):
        corrected += '.'
        mistakes += 1

    # 3️⃣ Common mistakes fix (dont → don't, i → I)
    contractions = {
        "dont": "don't",
        "cant": "can't",
        "wont": "won't",
        "i": "I"
    }

    words = corrected.split()  # Split sentence to words
    new_words = []
    for word in words:
        lw = word.lower()
        if lw in contractions:
            new_words.append(contractions[lw])
            mistakes += 1
        else:
            new_words.append(word)
    corrected = ' '.join(new_words)

    return corrected, mistakes
