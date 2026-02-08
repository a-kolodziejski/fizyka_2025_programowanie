# -*- coding: utf-8 -*-
"""
Created on Tue Jan 27 11:39:13 2026

@author: skrutskevych
"""


klucz=["A","C","A","A","D","B","C","A","D","A","C","A","D","A","A","C","B","B","A","D"]
blad=[]
tak=0
odp_str=""
odp_list=[]

odp=open("odp.txt",'r')
odp_str=odp.read()
odp.close()
for i in range(20):
    odp_list.append(odp_str[i])
    
print(odp_list)
print(klucz)

for i in range(20):
    if klucz[i]==odp_list[i]:
        tak=tak+1
    else:
        blad.append(i+1)
        
if tak>=11:
    print("egzamin zdany")
else:
    print("egzamin niezdany")
    
print("Poprawne odpowiedzi: ",tak, "/ 20")
print("Błędne odpowiedzi: ",len(blad), "/ 20")
if len(blad)>0:
    print("Lista pytań z błędem: ", blad)

    


