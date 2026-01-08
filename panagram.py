import logging
logging.disable(level=logging.DEBUG)

logging.basicConfig(
    level=logging.DEBUG, 
    format='%(asctime)s - %(levelname)s: %(message)s')

alphaList = []
logging.debug(f"Initialization: {alphaList}")

def main():
    sentence = input("Enter: ")
    logging.debug(f"Input: {sentence}")
    _panagram(sentence)
    logging.debug(f"List update: {alphaList}")
    total = count()
    if total == 26:
        print("It's a panagram.")
    else:
        print("It's just NOT a panagram")
    

def _panagram(sentence):
    for i in range(len(sentence)):
        sentence[i].upper()
        if sentence[i].isalpha():
            logging.debug(f"Loop position: {sentence[i]}")
            if sentence[i] not in alphaList:
                alphaList.append(sentence[i])
                logging.debug(f"List update within loop: {alphaList}")
            else:
                continue
    
def count():
    logging.debug(f"List in count function: {alphaList}")
    total = len(alphaList)
    logging.debug(f"Total in function: {total}")
    return total

if __name__ == "__main__":
    main()