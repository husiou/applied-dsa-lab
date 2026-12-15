# Applied DSA Lab

I’m using this repo to build projects with data structures and algorithms.

## Stage 1: File Compressor

First up is a file compressor using Huffman coding. The compression code will be in Python, with a browser interface for picking a file and downloading the result. A local server will connect the two, so files stay on my computer.

Things I’ll work on:

- Counting byte frequencies
- Building a Huffman tree with a min-priority queue
- Packing bits into a binary file
- Decompressing files and checking that the bytes match
- Showing the tree, codes, and compression results in the interface

Some files may get bigger instead of smaller. The important part is that decompressing them gives back the exact original file.

## Folders

- `file_compressor/backend/` — file-compressor Python code
- `file_compressor/tests/` — file-compressor tests
- `frontend/` — browser interface

This is a work in progress. [`LEARNING_TASKS.md`](LEARNING_TASKS.md) has the task list I’m working from.
