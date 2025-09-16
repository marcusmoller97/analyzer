#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""main document for analyzer"""
import analyzer
def main():
    """ Menu for your analyzer program"""
    filename = "phil.txt"
    stop = False
    while not stop:
        print("lines) Count lines")
        print("words) Count words")
        print("letters) Count letters")
        print("word_frequency) Find the 7 most used words")
        print("all) Do everything")
        print("change) Change file")
        print("Press 'q' to quit")
        choice = input("-->")
        if choice == "q":
            print("The program has ended!")
            stop = True
        elif choice == "change":
            filename = input("Enter filename: ")
        elif choice == "lines":
            print(analyzer.analyze_lines(filename))
        elif choice == "words":
            print(analyzer.analyze_words(filename))
        elif choice == "letters":
            print(analyzer.analyze_letters(filename))
        elif choice == "word_frequency":
            print(analyzer.word_frequency(filename))
        elif choice == "letter_frequency":
            print(analyzer.letter_frequency(filename))
        elif choice == "all":
            print(analyzer.all_information(
                total_lines=analyzer.analyze_lines(filename),
                total_words=analyzer.analyze_words(filename),
                total_letters=analyzer.analyze_letters(filename),
                words_frequency=analyzer.word_frequency(filename),
                letters_frequency=analyzer.letter_frequency(filename) 
            ))
        else:
            print("That is not a valid choice!")
        if not stop:
            input("\nPress enter to continue...")


if __name__ == "__main__":
    main()
