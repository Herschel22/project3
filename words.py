def num_letters(num_rows, num_columns):
    return (num_rows*2)+(num_columns-2)*2

assert num_letters(3, 4) == 10  
assert num_letters(13,4) == 30
assert num_letters(6,7) == 22
assert num_letters(6,4) == 16
assert num_letters(4,4) == 12
print("Checking assertions.")
