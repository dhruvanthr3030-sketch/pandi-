from nltk.util import ngrams 
sentence="AI is a branch of computer science"
n=2
bigram=ngrams(sentence.split(),n)
for grams in bigram:
    print(grams)