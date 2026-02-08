# -*- coding: utf-8 -*-
"""
Created on Tue Jan 27 11:06:06 2026

@author: skrutskevych
"""
from string import ascii_lowercase
from string import ascii_uppercase

import random

#zadanie 1

haslo=""

male= ascii_lowercase

duze=ascii_uppercase

cyfry="0123456789"


length=random.randint(7,25)
length_male=random.randint(1,length-3)
length_duze=random.randint(1,length-length_male)
length_cyfry=length-length_male-length_duze

i=0
while i<length_male:
    haslo=haslo+male[random.randint(0,len(male)-1)]
    i=i+1
    
i=0
while i<length_duze:
    haslo=haslo+duze[random.randint(0,len(duze)-1)]
    i=i+1

i=0
while i<length_cyfry:
    haslo=haslo+cyfry[random.randint(0,len(cyfry)-1)]
    i=i+1
    
print(haslo)