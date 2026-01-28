import logging
logging.basicConfig(
    level=logging.DEBUG, 
    format='%(asctime)s - %(levelname)s : %(message)s'
    )

def calculate_grade_average(grade_sum, number_of_grades):
    logging.debug(f"Input: grade_sum: {grade_sum}")
    logging.debug(f"Input: number_of_grades {number_of_grades}")
    grade_average = int(grade_sum / number_of_grades)
    logging.info(f"Input: grade_average {grade_average}")
    return grade_average

counter = 0
total = 0
logging.debug(f"Counters: counter = {counter}; total = {total}")

while True:
    print('Enter a grade, or "done" if done entering grades:')
    grade = input()
    logging.debug(f"Grade input = {grade}")
    if grade == 'done':
        logging.info(f"Grade input = {grade}")
        break
    counter = counter + 1
    total = total + int(grade)
    logging.debug(f"Counters after input: counter = {counter}; total = {total}")

avg = calculate_grade_average(total, counter)
logging.info(f"Input: final grade_average {avg}")
print('The grade average is:', avg)