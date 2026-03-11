# import necessary libraries 
import math

# 1 DONE
def euclid_dist(point1,point2):
    x1, y1 = point1
    x2, y2 = point2
    dist=math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)
    return dist
     

# 2 DONE
def sum_ns(n):
  if n<10:
    nn = n * 10 + n
    nnn = nn * 10 + n
    
  elif n<100:
    nn = n*100 + n
    nnn = nn*100 + n
    
  else:
    nn = n*1000 + n
    nnn = nn*1000 + n
    
  sum = n + nn + nnn
  return sum

sum_ns(72)

# 3 DONE
def perfect_square(x):
    n=math.sqrt(x)
    if n.is_integer():
        return f"{int(x)} is a perfect square of {int(n)}"
    else:
        return False

perfect_square(13)

# 4 DONE
def is_palindrome(in_string):
    in_string = in_string.replace(" ","").lower()
    return in_string==in_string[::-1]


# 5 DONE
def count_letter_types(in_string):
    upper_num=0
    lower_num=0
    space_num=0

    for char in in_string:
        if char.isupper():
            upper_num += 1
        elif char.islower():
            lower_num += 1
        elif char.isspace():
            space_num += 1

    str_dict = {
        'upper':upper_num,
        'lower':lower_num,
        'space':space_num
    }
    return str_dict



# 6 DONE
def count_word_lengths(in_str):
    tokens=in_str.split()
    tkn_lens = {}

    for tkn in tokens:
        tkn = ''.join(char for char in tkn if char.isalnum())
        tkn_len = len(tkn)

        if tkn_len in tkn_lens:
            tkn_lens[tkn_len].append(tkn)
        else:
            tkn_lens[tkn_len] = [tkn]

    return tkn_lens


# 7 DONE
def n_list(n):
    if n>9 or n<2:
        return "Invalid input: enter a number between 2 and 9"
    
    else:
        result = []


        for i in range(n*100+1):
            if i % n == 0 and str(n) in str(i):
                result.append(i)
        return result


# 8
def evens_mean_max(numbers):
    even_sum = 0
    max_even = None
    max_even_count = 0

    for num in numbers:
        if num % 2 == 0:
            even_sum += num

            if max_even is None or num > max_even:
                max_even = num
                max_even_count = 1
            elif num == max_even:
                max_even_count += 1

    
    print(f"The sum of the even numbers is {even_sum}.")
    if max_even is not None:
        print(f"The maximum of the even numbers is {max_even} and it appears {max_even_count} time(s) in the list.")
    else:
        print("There are no even numbers in the list.")

# Example usage:
numbers1 = [1, 2, 3, 4, 5, 6]
evens_mean_max(numbers1)

numbers2 = [1, 7, 2, 3, 7, 4, 5, 6, 7, 6]
evens_mean_max(numbers2)
