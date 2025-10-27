from plot_functions import * 


data = [4,2,6,7,5,6,8,5,8,6]
n_bins = 3
make_hist(data,n_bins)
word = 'phenomenon'
d = {}
for letter in word:
    d[letter] = d.get(letter,0)+1
make_bar(d)
