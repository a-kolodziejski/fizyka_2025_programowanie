# -*- coding: utf-8 -*-
"""
Created on Tue Jan 27 11:33:52 2026

@author: kantczak
"""
correct_answers = ['A','C','A','A','D','B','C','A','D','A','C','A','D','A','A','C','B','B','A','D']
correct = 0
incorrect = 0
answers = []
incorrect_questions = []
file = 'answers.txt'

with open(file, 'r') as f:
    for line in f:
        answers.append(line.strip().upper())

for i in range(20):
    if answers[i] == correct_answers[i]:
        correct += 1
    else:
        incorrect += 1
        incorrect_questions.append(i + 1)
        
print(f'poprawne: {correct}, bledy: {incorrect}')

