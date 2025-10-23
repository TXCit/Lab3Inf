# Author = Komlev Maxim Vladimirovich
# Group = P3111
# Date = 23.10.2025

import re

def msg(text):   
    pattern = re.compile(r"-?\d+")
    def replace(m):
        x = int(m.group())
        result = 5 * x**3 - 13
        return str(result)                          
    return pattern.sub(replace, text)
tests = [
    "15 + 22 = 37",                 
    "5 котов и 2 собаки",           
    "0 градусов, потом -3",         
    "100, потом 10, потом 1",       
    "без чисел вообще",             
]
for test in tests:
    print("Ввод:   ", test)
    print("Вывод:  ", msg(test))

    print()
