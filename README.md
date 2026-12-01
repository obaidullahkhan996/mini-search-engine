# Mini Search Engine

A simple search engine built with Python that searches through text files and displays relevant results. I built this project to practice file handling, searching, sorting, and working with text using Python.

## Features

- Search multiple keywords at once
- Search through multiple text files
- Count keyword occurrences
- Display matching lines from files
- Show matched keywords
- Rank results based on matched keywords and occurrence count
- Highlight searched words in uppercase
- Display the total number of matching files
- Handle searches with no results

## How it works

The program reads `.txt` files from a data folder and checks them against the user's search query. It counts keyword occurrences, collects matching lines, and ranks files based on how many different keywords they contain and their total occurrence count. Matching keywords are highlighted in the output to make results easier to read.

## Technologies Used

- Python
- pathlib
- Regular Expressions (`re`)

## Project Structure

```text
mini-search-engine/
│
├── search_engine.py
│
└── data/
    ├── python.txt
    ├── ai.txt
    └── programming.txt
```

## How to Run

1. Clone or download this repository.
2. Make sure Python is installed.
3. Keep the text files inside the `data` folder.
4. Run the program:

```bash
python search_engine.py
```

5. Enter the keywords you want to search for.

## Example

```text
What do you want to search for? python

=== SEARCH RESULTS ===
Total matching files: 2
Count: 2
Name: python.txt
Matched keywords: python
Matching lines:
- PYTHON is a programming language.
- PYTHON is useful for AI, automation, and data science.
```

## What I Learned

While building this project, I practiced reading files with pathlib, searching for multiple keywords, collecting matching lines, counting occurrences, sorting search results, using lambda functions, and highlighting text with regular expressions.

This project helped me understand how a basic search system works and gave me more practice combining different Python concepts into one program.
