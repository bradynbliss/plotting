import matplotlib.pyplot as plt

def make_hist(counts,b):
    plt.hist(counts, bins = b)
    plt.title("My histogram")
    plt.show()
def make_bar(d):
    plt.bar(list(d.keys()),d.values())
    plt.show()
