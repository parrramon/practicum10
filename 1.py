def letters_count(sentence):
    vowels = set('аеёищуыэюя')
    consonants = set('бвгджзйклмнпрстфхцчшщ')

    sentence = sentence.lower()

    vowel_count = 0
    consonant_count = 0

    for char in sentence:
        if char in vowels:
            vowel_count += 1
        elif char in consonants:
            consonant_count += 1

    print('Гласных:', vowel_count)
    print('Согласных:', consonant_count)


letters_count('привет мир!')