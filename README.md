# 📦 Dynamic File Compression Utility

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Data Structures](https://img.shields.io/badge/DSA-Heaps%20%7C%20Trees-orange.svg)
![Build Status](https://img.shields.io/badge/Status-Completed-success.svg)

## 📌 Project Overview
The **Dynamic File Compression Utility** is a command-line application that implements lossless file compression. It uses the **Huffman Coding Algorithm** to significantly reduce the size of text files, demonstrating real-world applications of Data Structures and Algorithms.

## 🎯 Problem Statement
Large text and log files consume excessive disk space and network bandwidth. Standard ASCII encoding uses 8 bits per character, regardless of how frequently a character appears. This utility solves this by assigning variable-length bit codes based on character frequency.

## 🧠 DSA Concepts Utilized
*   **Hash Maps (Dictionaries):** To store character frequencies efficiently in $O(N)$ time.
*   **Min Heaps (Priority Queue):** To extract the two minimum frequency characters in $O(\log N)$ time.
*   **Binary Trees:** To construct the Huffman Tree.
*   **Depth First Search (DFS):** To traverse the tree and generate binary codes.

## 📁 Folder Structure
```text
Dynamic-File-Compression-Utility/
├── input_files/          # Place your original .txt files here
├── compressed_files/     # Compressed .bin files 
├── decompressed_files/   # Recovered .txt files
├── src/                  # Core logic
│   └── huffman.py        
├── main.py               # CLI Application
└── README.md             
```

## 🚀 How to Run
1. Clone the repository: `git clone https://github.com/yourusername/Dynamic-File-Compression-Utility.git`
2. Navigate to the folder: `cd Dynamic-File-Compression-Utility`
3. Run the script: `python main.py`

## 📊 Sample Output
```text
File Compressed Successfully: compressed_files/demo.bin
Original Size: 7000 bytes
Compressed Size: 1824 bytes
Space Saved: 73.94%
File Decompressed Successfully: decompressed_files/demo_recovered.txt
```

## 🎓 Learning Outcomes
*   Mastered Heap and Tree data structures.
*   Learned byte-level file handling and bit manipulation in Python.
*   Understood how enterprise zipping tools (like WinRAR/7zip) work fundamentally.
