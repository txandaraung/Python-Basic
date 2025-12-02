# 2_close.py

file = open("sample.txt", "r")

if file:
    print("File Open")

file.close()