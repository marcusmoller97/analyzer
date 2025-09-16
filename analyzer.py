#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""functions for analyzer"""

def analyze_lines(filename):
    """
        Counts the lines in a textfile and returns the number of lines.
    """
    with open(filename) as filehandle:
        line_list = filehandle.readlines()
        total_lines = len(line_list)
    return total_lines

def analyze_words(filename):
    """ Counts the total numbers of words in phil.txt """
    word = ""
    data_list = []
    with open(filename) as filehandle:
        data_string = filehandle.read()
        for count, char in enumerate(data_string):
            if char in (' ', '\n'):
                data_list.append(word)
                word = ""
            else:
                word += char
                if count == len(data_string) - 1:
                    data_list.append(word)
    total_word = len(data_list)
    return total_word

def analyze_letters(filename):
    """ Counts the total numbers of letters in a file"""
    with open(filename) as file:
        data = file.read()
    count = 0
    for char in data:
        if char.isalpha():
            count += 1
    return count

def word_percent_of_text(word_accr, total_words):
    """ Function to count the frequency of a word in percent"""
    percent = (word_accr/total_words) * 100
    percent = round(percent, 1)
    return percent

def word_frequency(filename):
    """ return the 7 most frequently used words."""
    string_return = ""
    some_dictionary = {}
    counter = 0
    count = 0
    
    with open(filename) as file:
        for line in file:
            line = line.lower()
            for word in line.split():
                word = word.replace(",", "").replace(".", "")
                counter += 1
                if word not in some_dictionary:
                    some_dictionary[word] = 1
                else:
                    some_dictionary[word] += 1
        some_dictionary = dict(sorted(some_dictionary.items(), reverse=True, key=lambda item: (item[1], item[0])))
        for key, ele in some_dictionary.items():
            if count == 7:
                break
            else:
                percentage_frequency = word_percent_of_text(ele, counter)
                string_return += (
                key + ": " + str(ele)
                + " | " + str(percentage_frequency)
                + "%\n"
                )
                count += 1
    return string_return

def letter_frequency(filename):
    """ return the 7 most frequently used letters."""
    string_result = ""
    char_dict = {}
    count = 0
    with open(filename) as file:
        for line in file:
            line = line.lower()
            line = line.replace(" ", "").replace(",", "").replace(".", "").replace("\n", "")
            for char in line:
                if char not in char_dict:
                    char_dict[char] = 1
                else:
                    char_dict[char] += 1 
            char_dict = dict(sorted(char_dict.items(), reverse=True, key=lambda item: (item[1], item[0])))
        for key, ele in char_dict.items():
            if count == 7:
                break
            else:
                percentage_frequency = word_percent_of_text(ele, analyze_letters(filename))
                string_result += (
                key + ": " + str(ele)
                + " | " + str(percentage_frequency)
                + "%\n"
                )
                count += 1  
    return string_result

def all_information(
        total_lines,
        total_words,
        total_letters,
        words_frequency,
        letters_frequency 
    ):
    """Outputs all the informatin from a file"""
    all_information_string = (
        str(total_lines) +
        "\n" +
        str(total_words) +
        "\n" +
        str(total_letters) +
        "\n" +
        str(words_frequency) +
        str(letters_frequency)
    )
    return all_information_string
