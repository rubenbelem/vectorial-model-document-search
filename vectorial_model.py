import os
from collections import defaultdict
from math import log1p, sqrt

tf = defaultdict(int)

idf = defaultdict(set)

vectors = []

N = 0

for filename in os.listdir("documents"):
    doc_vector = defaultdict(int)
    with open(os.path.join('documents', filename), 'r') as file:
        N += 1
        for line in file:
            words = line.strip().split()

            for word in words:
                doc_vector[word] += 1
                idf[word].add(filename)

    vectors.append((filename, doc_vector))

for key in idf:
    idf[key] = log1p((float(N)) / float(len(idf[key])))

for doc in vectors:
    doc_dict = doc[1]
    for key in doc_dict:
        doc_dict[key] = float(doc_dict[key]) * idf[key]

def calc_score(v_doc, v_query):
    norm_query = 0.0
    norm_doc = 0.0
    prod = 0.0

    for word in v_query:
        prod += v_query[word] * v_doc[word]
        norm_query += pow(v_query[word], 2)

    for word in v_doc:
        norm_doc += pow(v_doc[word], 2)

    return (prod / (sqrt(norm_doc) + sqrt(norm_query)))

if __name__ == '__main__':
    while True:
        Q = input('Enter query: ')
        vector_Q = defaultdict(int)
        words = Q.strip().split()

        for word in words:
            vector_Q[word] += 1

        for key in vector_Q:
            if key in idf:
                vector_Q[key] *= idf[key]
            else:
                vector_Q[key] = 0.0

        ranks = []

        for doc in vectors:
            vector = doc[1]
            ranks.append((doc[0], calc_score(vector, vector_Q)))

        ranks = sorted(ranks, key=lambda score: score[1], reverse=True)
        print('\nDoc\t\tSimilarity\n')
        for d in ranks:
            print(f'{d[0]}\t\t{d[1]}')

        print()

