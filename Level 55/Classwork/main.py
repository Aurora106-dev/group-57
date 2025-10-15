# codewars 1

def abbrev_name(name):
    upper_name = name.split(' ')
    words = [word[0].upper()for word in upper_name]
    return '.'.join(words)

# codewars 2

def dna_to_rna(dna):
    return dna.replace('T', 'U')

# codewars 3

def is_isogram(string):
    lower_string = string.lower()
    return len(lower_string) == len(set(lower_string))

# codewars 4
def vaporcode(s):
    first = [fi.upper()for fi in s if fi != ' '] 
    return '  '.join(first)

# codewars 5

def collatz(n):
    count = 1
    while n > 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        
        count += 1
    return count