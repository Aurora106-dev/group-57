# codewars 1

def check_exam(arr1, arr2):
    score = 0
    
    for correct_answer, student_answer in zip(arr1, arr2):
        if student_answer == ' ' or student_answer == "":
            pass
        elif student_answer == correct_answer:
            score += 4
        else:
            score -= 1      
    return max(0, score)

# codewars 2

def remove(s):
    if s.endswith('!'):
        return s[:-1]
    else:
        return s
    
# codewars 3

def get_real_floor(n):
    if n <= 0:
        return n
    elif n < 13:
        return n - 1
    else:
        return n - 2
