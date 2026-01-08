import os

def currentPath():
    print("Current working directory.")
    print(os.getcwd())
    print()

currentPath()
os.chdir("/..")
currentPath()