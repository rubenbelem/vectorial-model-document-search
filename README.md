# Vectorial Search Model

A simple Python implementation of a TF-IDF (Term Frequency-Inverse Document Frequency) vectorial search model for document similarity and retrieval.

This was implemented back in 2017 when I was studying Information Retrieval in college. The goal with this simple implementation and a document _corpus_ with very short vocabulary ("A", "B", "C") is to get a intuition on how vectorial model with TF-IDF works, by experimenting with queries like "A", "B", "A B", "A B C", "ZZ" (outside of vocabulary).

## Overview

This project implements a classic information retrieval system that:
- Processes text documents and creates TF-IDF vectors
- Allows users to input search queries
- Returns documents ranked by similarity to the query using cosine similarity

## Features

- **TF-IDF Vectorization**: Converts documents into numerical vectors based on term frequency and inverse document frequency
- **Cosine Similarity**: Calculates similarity between query and documents using cosine similarity metric
- **Interactive Search**: Command-line interface for entering queries and viewing results
- **Ranked Results**: Documents are returned sorted by similarity score in descending order

## Project Structure

```
search-vetorial/
├── documents/          # Directory containing text documents to search
│   ├── D1             # Sample document 1
│   ├── D2             # Sample document 2
│   ├── D3             # Sample document 3
│   └── D4             # Sample document 4
├── vectorial_model.py  # Main search engine implementation
└── README.md          # This file
```

## Requirements

- Python 3.x
- No external dependencies (uses only built-in Python libraries)

## Installation

1. Clone or download this repository
2. Ensure you have Python 3.x installed
3. Navigate to the project directory

```bash
cd search-vetorial
```

## Usage

### Preparing Documents

1. Place your text documents in the `documents/` directory
2. Documents should be plain text files
3. Each document will be automatically processed when the program runs

### Running the Search Engine

Execute the main script:

```bash
python vectorial_model.py
```

### Searching Documents

1. When prompted with "Enter query:", type your search terms
2. Press Enter to see results
3. Results will show:
   - Document name
   - Similarity score (higher = more similar)
4. To search again, enter a new query
5. To exit, use Ctrl+C (Cmd+C on Mac)

### Example

```
Enter query: B
Doc     Similarity
D4      0.7324081924454066
D1      0.3120538402936848
D3      0.0
D2      0.0
```

## How It Works

### 1. Document Processing
- Reads all files from the `documents/` directory
- Tokenizes text by splitting on spaces
- Counts term frequencies for each document

### 2. TF-IDF Calculation
- **Term Frequency (TF)**: Number of times a term appears in a document
- **Inverse Document Frequency (IDF)**: `log(N / df)` where N is total documents and df is document frequency
- **TF-IDF**: TF × IDF for each term

### 3. Query Processing
- Converts user query into TF-IDF vector using same vocabulary
- Unknown terms (not in document collection) are assigned weight 0

### 4. Similarity Calculation
- Uses cosine similarity: `(A · B) / (||A|| × ||B||)`
- Where A is document vector and B is query vector
- Results in similarity score between 0 and 1

## Mathematical Foundation

The cosine similarity formula used:

```
similarity(d, q) = (d · q) / (||d|| × ||q||)
```

Where:
- `d` is the document vector
- `q` is the query vector
- `·` represents dot product
- `||x||` represents the Euclidean norm

## Limitations

- Simple tokenization (splits only on spaces)
- No stemming or lemmatization
- No stop word removal
- Case-sensitive matching
- No handling of punctuation

## Potential Improvements

- Add text preprocessing (lowercase, punctuation removal)
- Implement stemming/lemmatization
- Add stop word filtering
- Support for different file formats
- Web interface
- More sophisticated similarity metrics
