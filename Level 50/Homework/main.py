def disemvowel(s):
    for i in "aeiouAEIOU":
        s = s.replace(i,'')
    return s

def no_space(x):
    str = ''
    for i in x:
        if i != ' ':
            str += i
    return str

def reverse(st):
    return " ".join(reversed(st.split())).strip()

def add_length(str_):
    answer = []
    for word in str_.split():
        answer.append(word + ' ' + str(len(word)))
    return answer
def move_zeros(lst):
    last_non_zero_index = 0

    for i in range(len(lst)):
        if lst[i] != 0:
            lst[last_non_zero_index] = lst[i]
            last_non_zero_index += 1
    
    for i in range(last_non_zero_index, len(lst)):
        lst[i] = 0

    return lst
def remove_url_anchor(url):
  return url.split('#')[0]
def small_enough(array, limit):
    for i in array:
        if i > limit:
            return False
    return True
def dont_give_me_five(start,end):
    count = 0
    for num in range(start, end + 1):
        if "5" not in str(num):
            count += 1
    
    return count
def find_it(seq):
    for i in seq:
        if seq.count(i)%2!=0:
            return i
def array_diff(a, b):
    result = []
    for item in a:
        if item not in b:
            result.append(item)
    return result