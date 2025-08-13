demo_letter = "e"
demo_word = "antidisestablishmentarianism"
demo_old_word = "fox"
demo_new_word = "cat"
demo_padded_word = "   padded word   "
demo_sentence = "The quick brown fox jumps over the lazy dog"
demo_sentence_with_numbers = "7 quick brown foxes jump over the 3 lazy dogs"

#1
def length_of_word(word):
    """
    Returns the length of the word
    :param word: The word to get the length from
    :return: The length of the word
    """
    return len(word)

#2
def capitalise_sentence(sentence):
    """
    Capitalizes the first letter of the first word in a sentence and returns it.
    (Not ideal for names like 'McDonalds' with capitals within the word)
    :param sentence: The sentence to capitalise
    :return: The capitalised sentence
    """
    return sentence.capitalize()

#3
def uppercase_word(word):
    """
    Converts the word to uppercase and returns it.
    :param word: word to convert to uppercase
    :return: uppercased word
    """
    return word.upper()

#4
def lowercase_word(word):
    """
    converts the word to lowercase and returns it.
    :param word: word to convert to lowercase
    :return: lowercased word
    """
    return word.lower()

#5
def replace_word(sentence, old_word, new_word):
    """
    Replaces the old word in a sentence with a new word and returns the modified sentence.
    :param sentence: The sentence to modify
    :param old_word: The word to replace
    :param new_word: The word to replace the old word with
    :return: The modified sentence
    """
    return sentence.replace(old_word, new_word)

#6
def get_word_in_sentence_position(sentence, word):
    """
    Finds the index of a word in a sentence and returns it.
    If the word is not found, it returns -1.
    :param sentence: Sentence that we're looking for a word in
    :param word: Word to look for
    :return: Index of word if found, -1 otherwise.
    """
    word_index = sentence.find(word)
    if word_index == -1:
        return -1
    else:
        return word_index

#7
def strip_word(sentence):
    """
    Strips the leading and trailing spaces and returns it.
    :param sentence: sentence to be stripped
    :return: stripped sentence
    """
    return sentence.strip()

#8
def word_in_sentence(sentence, word):
    """
    Checks if a word is in a sentence and returns True or False.
    :param sentence: The sentence to check.
    :param word: The word to check.
    :return: True or False.
    """
    return word in sentence

#9
def combine_strings(string1, string2):
    """
    Combine two strings
    :param string1: The first string.
    :param string2: The second string.
    :return: Combined string.
    """
    return string1 + string2

#10
def itemise_word_and_return_uppercase(word):
    """
    Breaks work into letters and returns a list of uppercase letters.
    :param word: The word to iterate and uppercase.
    :return: A list the word letters in uppercase.
    """
    return [letter.upper() for letter in word]

#11
def replace_vowels_with_asterisk(word):
    """
    Replaces all vowels in a word with an asteriks
    :param word: The word to replace vowels with.
    :return: The modified word.
    """
    word = word.lower()  # Convert the word to lowercase to handle both cases
    vowels = ['a', 'e', 'i', 'o', 'u']
    for vowel in vowels:
        word = word.replace(vowel, '*')
    return word

#12
def print_specific_letter_positions_in_sentence(sentence, letter):
    """
    Finds index of a specific letter in a sentence and returns it.
    :param sentence: The sentence to iterate through.
    :param letter: The letter to find.
    :return: A list of the letter indexes(position) in the sentence.).
    """
    letter_position_list = []
    for index in range (len(sentence)):
        if sentence[index] == letter:
            letter_position_list.append(index)
    return letter_position_list

#13
def count_words_in_sentence(sentence):
    """
    Counts the amount of words in a sentence and returns value
    :param sentence: The sentence to iterate through.
    :return: The amount of words in the sentence.
    """
    return len(sentence.split())

#14
def strip_and_capitalise_sentence(sentence):
    """
    Strips the sentence and capitalises each word and returns list of capitalised words.
    :param sentence: The sentence to strip and capitalise
    :return: List of capitalised words.
    """
    word_list = []
    for word in sentence.split():
        word_list.append(word.capitalize())
    return word_list

#15
def reverse_a_sentence(sentence):
    """
    Reverses a sentence.
    :param sentence: The sentence to reverse.
    :return: The reversed sentence.
    """
    return sentence[::-1]

#16
def check_palidrome():
    return "Math questions SUCK!"

#27
def remove_all_digits(sentence):
    """
    Removes all digits from a sentence.
    :param sentence: The sentence to remove digits from.
    :return: Sentence without digits.
    """
    for letter in sentence:
        if letter.isdigit():
            sentence = sentence.replace(letter, '')
        sentence = ' '.join(sentence.split())
    return sentence


#TODO: Individualise tests and add try/except error handling rather than using a dict, I don't have time ahah.
def test_all_functions():
    """
    Run a simple demonstration test against each function and print the result.
    Returns a dictionary of outputs for further use.
    """

    # print helper to print tests uniformly? If thats a word?
    def print_function_and_result(function_name, answer):
        print(f"{function_name}: {answer}")

    results = {}

    # 1. length_of_word
    results["#1 length_of_word"] = length_of_word(demo_word)
    print_function_and_result("#1 length_of_word", results["#1 length_of_word"])

    # 2. capitalise_sentence
    results["#2 capitalise_sentence"] = capitalise_sentence(demo_sentence)
    print_function_and_result("#2 capitalise_sentence", results["#2 capitalise_sentence"])

    # 3. uppercase_word
    results["#3 uppercase_word"] = uppercase_word(demo_word)
    print_function_and_result("#3 uppercase_word", results["#3 uppercase_word"])

    # 4. lowercase_word
    results["#4 lowercase_word"] = lowercase_word(demo_word.upper())
    print_function_and_result("#4 lowercase_word", results["#4 lowercase_word"])

    # 5. replace_word
    results["#5 replace_word"] = replace_word(demo_sentence, demo_old_word, demo_new_word)
    print_function_and_result("#5 replace_word", results["#5 replace_word"])

    # 6. get_word_in_sentence_position
    results["#6 get_word_in_sentence_position"] = (get_word_in_sentence_position(demo_sentence, "fox"))
    print_function_and_result("#6 get_word_in_sentence_position", results["#6 get_word_in_sentence_position"])

    # 7. strip_word
    results["#7 strip_word"] = strip_word(demo_padded_word)
    print_function_and_result("#7 strip_word", f"'{results['#7 strip_word']}'")

    # 8. word_in_sentence
    results["#8 word_in_sentence"] = word_in_sentence(demo_sentence, "quick")
    print_function_and_result("#8 word_in_sentence", results["#8 word_in_sentence"])

    # 9. combine_strings
    results["#9 combine_strings"] = combine_strings("Hello, ", "world!")
    print_function_and_result("#9 combine_strings", results["#9 combine_strings"])

    # 10. itemise_word_and_return_uppercase
    results["#10 itemise_word_and_return_uppercase"] = (itemise_word_and_return_uppercase(demo_word[:8]))
    print_function_and_result("#10 itemise_word_and_return_uppercase", results["#10 itemise_word_and_return_uppercase"])

    # 11. replace_vowels_with_asterisk
    results["#11 replace_vowels_with_asterisk"] = (replace_vowels_with_asterisk(demo_word))
    print_function_and_result("#11 replace_vowels_with_asterisk", results["#11 replace_vowels_with_asterisk"])

    # 12. print_specific_letter_positions_in_sentence
    results["#12 print_specific_letter_positions_in_sentence"] = (print_specific_letter_positions_in_sentence(demo_sentence, demo_letter))
    print_function_and_result("#12 print_specific_letter_positions_in_sentence", results["#12 print_specific_letter_positions_in_sentence"])

    # 13. count_words_in_sentence
    results["#13 count_words_in_sentence"] = count_words_in_sentence(demo_sentence)
    print_function_and_result("#13 count_words_in_sentence", results["#13 count_words_in_sentence"])

    # 14. strip_and_capitalise_sentence
    results["#14 strip_and_capitalise_sentence"] = (strip_and_capitalise_sentence(demo_sentence))
    print_function_and_result("#14 strip_and_capitalise_sentence", results["#14 strip_and_capitalise_sentence"])

    # 15. reverse_a_sentence
    results["#15 reverse_a_sentence"] = reverse_a_sentence(demo_sentence)
    print_function_and_result("#15 reverse_a_sentence", results["#15 reverse_a_sentence"])

    # 16. check_palidrome (as-is)
    results["#16 check_palidrome"] = check_palidrome()
    print_function_and_result("#16 check_palidrome", results["#16 check_palidrome"])

    # 27. remove_all_digits
    results["#27 remove_all_digits"] = remove_all_digits(demo_sentence_with_numbers)
    print_function_and_result("#27 remove_all_digits", results["#27 remove_all_digits"])

    return results

test_all_functions()