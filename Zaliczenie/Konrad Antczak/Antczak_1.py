# -*- coding: utf-8 -*-
"""
Created on Tue Jan 27 11:07:58 2026

@author: kantczak
"""
import string
import random

def password_gen():
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    char = lower + upper + digits
    
    password = []
    password.append(random.choice(lower))
    password.append(random.choice(upper))
    password.append(random.choice(digits))
    
    for _ in range(7):
        password.append(random.choice(char))
        
    random.shuffle(password)
        
    return "".join(password)

print(password_gen())