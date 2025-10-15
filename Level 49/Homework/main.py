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