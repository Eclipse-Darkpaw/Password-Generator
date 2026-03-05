#!/usr/bin/python3
import sys
from random import randint
"""
Generates a list of passwords from a set wordlist called wordlist.txt
:param int: Number of passwords to generate
:return str: Prints a list of passwords
"""

'''
Author: Autumna1Equin0x.pet
Version 1.2.0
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


if len(sys.argv) > 1:
	try:
		num = int(sys.argv[1])
	except ValueError:
		print('argument must be a number')
else:
	num = 1

symbols = '!@#$%^&*?-='

words = []
with open("wordlist.txt") as file:
	for line in file:
		words.append(line.split()[0])

out = ''
for i in range(10):
	for j in range(num):
		word1 = words[randint(0,len(words)-1)].title()
		symbol = symbols[randint(0,len(symbols)-1)]
		word2 = words[randint(0,len(words)-1)].title()
		numbers = f'{randint(0,9)}{randint(0,9)}'
		out += f'{word1}{word2}{numbers}\t'
	out += '\n'

print(out)
