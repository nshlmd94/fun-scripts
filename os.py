import os

def currentPath():
    print("Current working directory.")
    print(os.getcwd())
    print()

def newPath(directory):
    print("New working directory.")
    os.chdir(directory)
    print(os.getcwd())
    print()

currentPath()
newDirectory = input()
os.mkdir(newDirectory)
newPath(newDirectory)

print(os.path())