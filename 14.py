def find_substring(text, substring, start=0, end=None):
    if end is None:
        end = len(text)

    if start < 0:
        start = 0

    if end > len(text):
        end = len(text)

    if substring == '':
        return start

    last_possible_index = end - len(substring)

    for current_index in range(start, last_possible_index + 1):
        is_match = True

        for substring_index in range(len(substring)):
            if text[current_index + substring_index] != substring[substring_index]:
                is_match = False
                break

        if is_match:
            return current_index

    return -1


def find_all_substrings(text, substring, start=0, end=None):
    if end is None:
        end = len(text)

    if start < 0:
        start = 0

    if end > len(text):
        end = len(text)

    if substring == '':
        all_indexes = []
        for index in range(start, end + 1):
            all_indexes.append(str(index))
        return ', '.join(all_indexes)

    found_indexes = []
    last_possible_index = end - len(substring)

    for current_index in range(start, last_possible_index + 1):
        is_match = True

        for substring_index in range(len(substring)):
            if text[current_index + substring_index] != substring[substring_index]:
                is_match = False
                break

        if is_match:
            found_indexes.append(str(current_index))

    return ', '.join(found_indexes)


print(find_substring('ATCGATCGA', 'TCG'))
print(find_all_substrings('ATCGATCGA', 'TCG'))