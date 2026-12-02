from collections import Counter
from itertools import count
from os import path

from matplotlib import pyplot as plt
import pandas as pd


def count_languages(file_path):
    data = pd.read_csv(file_path)
    counter = Counter()
    for resp in data["LanguageWorkedWith"].dropna():
        counter.update(resp.split(";"))
    return counter


def plot_languages(lang_counter, graf_path, top_n=10):
    top = lang_counter.most_common(top_n)[::-1]
    languages, popularity = zip(*top)
    #  not beauty
    # languages = []
    # popularity = []
    # for l, c in lang_counter.most_common(top_n):
    #     languages.append(l)
    #     popularity.append(c)
    # languages.reverse()
    # popularity.reverse()

    plt.barh(languages, popularity)
    plt.title("Most popular porgramming  languages")
    plt.xlabel("Number of people who use it")
    plt.ylabel("Programming  language")
    plt.tight_layout()
    plt.savefig(graf_path)


if __name__ == "__main__":
    file_path = path.join("files", "survey_light.csv")
    langs = count_languages(file_path)
    print(langs)
    plot_languages(langs, "lang.svg")
