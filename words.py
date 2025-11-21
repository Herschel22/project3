def num_letters(num_rows, num_columns):
    return (num_rows*2)+(num_columns-2)*2
import numpy as np
data = np.loadtxt("loop1.csv", delimiter=",", dtype=str, encoding = 'utf8')

assert num_letters(3, 4) == 10  
assert num_letters(13,4) == 30
assert num_letters(6,7) == 22
assert num_letters(6,4) == 16
assert num_letters(4,4) == 12
print("Checking assertions.")
words = []
rows, columns = data.shape
print(words)
 
i=0
for r in range(rows):
    for c in range(columns):
        word = data[r,c].rstrip()
        if word !="":
            words.append(word)

print(words)
assert len(words) == num_letters(rows, columns)
r=0
c=0
while c< columns:
    word1 = data[0,c]
    word2 = data[0, c+1]
    pair = word1 + word2
    if word !="":
        words.append(pair)
    c=c+2
r=1
c=0
while r< rows:
    word1 = data[r, columns-1]
    word2 = data[r+1, columns-1]
    pair = word1 + word2
    if word !="":
        words.append(pair)
    r=r+2
r=rows-1
c=columns-1
while c< columns:
    word1 = data[r, c-1]
    word2 = data[r, c-2]
    pair = word1 + word2
    if word !="":
        words.append(pair)
    c=c+2
r=rows-1
c=0
while r>0:
    word1 = data[r,c]
    word2= data[r-1,c]
    pair = word1 + word2
    if word !="":
        words.append(pair)

    r = r-2
print(words)
