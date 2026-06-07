# Plagiarism Detector Using String Matching Algorithms

## Project Overview

Plagiarism Detector Using String Matching Algorithms is a Data Structures and Algorithms (DSA) project designed to identify copied or duplicated textual content between documents.

The system applies multiple pattern matching algorithms including:

* Naive String Matching
* Knuth-Morris-Pratt (KMP)
* Rabin-Karp (Rolling Hash)

The project demonstrates how classical string matching algorithms can be applied in real-world academic integrity systems, document verification platforms, content moderation tools, and educational technology solutions.

A modern Streamlit-based interface allows users to compare documents, visualize matched content, calculate plagiarism percentages, and benchmark algorithm performance.

---

## Problem Statement

Plagiarism has become a major challenge in:

* Universities
* Colleges
* Online learning platforms
* Research publications
* Content publishing platforms
* Assignment evaluation systems

Manual verification of copied content is time-consuming and error-prone.

This project automates plagiarism detection by analyzing textual similarity using efficient string matching algorithms and reporting duplicated content with measurable plagiarism scores.

---

## Objectives

* Detect copied content between documents
* Compare performance of multiple string matching algorithms
* Demonstrate practical applications of DSA concepts
* Generate plagiarism similarity reports
* Highlight matching text segments
* Provide an interactive user interface for analysis

---

## Features

### Real-Time Document Comparison

* Compare two documents instantly
* Detect matching phrases and sentences
* Calculate plagiarism percentage
* Highlight copied content

### Multiple String Matching Algorithms

* Naive String Matching
* Knuth-Morris-Pratt (KMP)
* Rabin-Karp Rolling Hash

### Bulk Document Processing

* Analyze multiple submissions
* Compare against a master document
* Generate plagiarism scores for each file

### Algorithm Benchmarking

* Compare execution times
* Measure algorithm efficiency
* Analyze practical performance differences

### Text Preprocessing

* Case normalization
* Special character removal
* Sentence tokenization
* Text cleaning

### Interactive Dashboard

* Streamlit-based interface
* Upload text documents
* Visual analytics
* Real-time results

---

## DSA Concepts Used

### String Matching Algorithms

#### Naive String Matching

Brute-force comparison approach.

Time Complexity:

O(n × m)

Where:

* n = text length
* m = pattern length

---

#### Knuth-Morris-Pratt (KMP)

Uses Longest Prefix Suffix (LPS) array to avoid redundant comparisons.

Time Complexity:

O(n + m)

Advantages:

* Faster than brute force
* Deterministic performance
* Efficient for large documents

---

#### Rabin-Karp Algorithm

Uses rolling hash technique for pattern matching.

Average Time Complexity:

O(n + m)

Worst Case:

O(n × m)

Advantages:

* Fast hash-based searching
* Efficient for multiple pattern searches

---

### Additional DSA Concepts

* Hashing
* Rolling Hash
* Arrays
* Dynamic Pattern Matching
* Sliding Window Technique
* String Processing
* File Handling
* Time Complexity Analysis

---

## Project Architecture

Input Documents
|
v
Text Preprocessing
|
v
Sentence Tokenization
|
v
String Matching Engine
|        |        |
v        v        v
Naive     KMP   Rabin-Karp
|
v
Similarity Calculation
|
v
Matched Phrase Extraction
|
v
Plagiarism Report Generation
|
v
Final Dashboard Output

---

## Folder Structure

```text
Plagiarism-Detector-String-Matching/
│
├── documents/
│   ├── original.txt
│   └── suspect.txt
│
├── src/
│   ├── __init__.py
│   ├── preprocessing.py
│   └── algorithms.py
│
├── images/
│
├── README.md
├── requirements.txt
└── main.py
```

### Folder Description

#### documents/

Contains testing documents used for plagiarism detection.

#### src/

Contains core algorithm implementations and preprocessing utilities.

#### images/

Stores screenshots, flowcharts, output images, and GitHub documentation assets.

#### main.py

Streamlit application entry point.

#### requirements.txt

Project dependencies.

---

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/Plagiarism-Detector-String-Matching.git

cd Plagiarism-Detector-String-Matching
```

### Create Virtual Environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Mac/Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Required Libraries

```text
streamlit
```

Install manually if required:

```bash
pip install streamlit
```

---

## Running the Project

```bash
streamlit run main.py
```

After execution:

```text
Local URL:
http://localhost:8501
```

Open the URL in your browser.


---


---

## Performance Comparison

| Algorithm  | Time Complexity | Space Complexity |
| ---------- | --------------- | ---------------- |
| Naive      | O(n × m)        | O(1)             |
| KMP        | O(n + m)        | O(m)             |
| Rabin-Karp | O(n + m) Avg    | O(1)             |

---

## Real-World Applications

### Education

* Assignment verification
* Thesis checking
* Academic integrity monitoring

### Publishing

* Article duplication detection
* Content verification

### Research

* Research paper comparison
* Literature review validation

### EdTech Platforms

* Online assessment systems
* Coding assignment evaluation

### Content Platforms

* Blog plagiarism detection
* Duplicate content analysis

---

## Learning Outcomes

Through this project, I learned:

* Advanced string matching algorithms
* KMP implementation
* Rabin-Karp rolling hash mechanism
* Text preprocessing techniques
* Pattern searching optimization
* Time complexity analysis
* Streamlit application development
* Real-world DSA applications
* Software project structuring
* GitHub project documentation

---


---


---


