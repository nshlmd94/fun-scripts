import time

def main():
    seconds = int(input("Pause by how much: "))
    countdown(seconds)

def countdown(seconds):
    for i in range(seconds):
        if(i % 2 == 0):
            print("Tick")
            time.sleep(1)
        else:
            print("Tock")
            time.sleep(1)

if __name__ == "__main__":
    main()