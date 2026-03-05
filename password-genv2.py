#!/usr/bin/python3
import sys
from random import randint
"""
Generates a list of passwords from a set wordlist called wordlist.txt
usage: ./password-gen.py format <number to generate>
:param str: String consisting of 'w','s','n' that determines the password format. w will give a word, s will add a symbol, n will add a number. (ww = TwoWord, wsw=Two-Words, nw=2Words)
:param int: Number of passwords to generate
:return str: Prints a list of passwords
"""

'''
Author: Autumna1Equin0x.pet
Version 2.0.0
             ▒
             ▒
            ▒ ▒
            ▒ ▒
           ▒   ▒
           ▒   ▒
          ▒     ▒
          ▒     ▒
 ██████▒▒▒▒▒▒▒▒▒▒▒▒▒██████
   ███   ▒       ▒   ███
      ██▒         ▒██
        ▒███   ███▒
       ▒    ███    ▒
       ▒ ███   ███ ▒
      ▒██         ██▒
'''
def __main__(formatting='wwsnn', num=1):
	out = ''

	for i in range(num):
		out += f'{formatdecoder(formatting)}\n'

	print(out)


def word():
	return words[randint(0,len(words)-1)].title()

def symbol():
	return symbols[randint(0, len(symbols)-1)]

def number():
	return randint(0,9)

def formatdecoder(format):
	'''
	Reads an input string and outputs a password with the requested format
	'''
	switcher = {'w': word, 's':symbol, 'n':number}

	password = ""

	for char in format:
		part = switcher[char]
		password += f'{part()}'

	return password


words = []
with open("wordlist.txt") as file:
	for line in file:
		words.append(line.split()[0])

symbols = '!@#$%^&*?-='

if len(sys.argv) == 1:
	__main__()
elif len(sys.argv) == 2:
	__main__(str(sys.argv[1]))
else:
	__main__(str(sys.argv[1]), int(sys.argv[2]))
