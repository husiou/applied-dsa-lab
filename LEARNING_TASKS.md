# Learning and Implementation Tasks

This project is the first stage of Applied DSA Lab: a Python Huffman-compression implementation with a shared browser frontend and a local API. Keep this project's Python code in `file_compressor/backend/` and its tests in `file_compressor/tests/`. Other projects can have their own `backend/` and `tests/` folders; the shared browser frontend stays in `frontend/`. The API framework is a later choice, not a prerequisite for learning Huffman coding.

Work through the tasks in order, at your own pace. The goal is to understand and write the implementation yourself. Use these tasks as a roadmap and ask for hints, explanations, or code review when you get stuck.

## 1. Strengthen the Python foundations

- Review Python types, lists, dictionaries, classes, and static methods.
- Practice working with binary strings and converting text to bytes.
- Add and run unit tests before changing the Huffman implementation.

### Concepts to learn

- Python classes and object instances
- Hash maps/dictionaries
- Type hints
- Exception handling
- Unit testing
- Unicode and UTF-8

### Resources

- [Python tutorial](https://docs.python.org/3/tutorial/)
- [Python classes](https://docs.python.org/3/tutorial/classes.html)
- [Python dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)
- [Python unittest](https://docs.python.org/3/library/unittest.html)
- [Unicode HOWTO](https://docs.python.org/3/howto/unicode.html)

## 2. Implement the priority queue

The existing heap-based queue is in `file_compressor/backend/pri_queue.py`.

- Verify enqueue and dequeue behavior with ascending priorities.
- Verify parent, child, bubble-up, and bubble-down index calculations.
- Add tests for the smallest queue, one item, equal priorities, and an empty dequeue.
- Decide and document how ties should be resolved.

### Concepts to learn

- Min-heaps
- Complete binary trees
- Heap indexes
- Time complexity

### Resources

- [Python heapq module](https://docs.python.org/3/library/heapq.html)
- [Heap data structure overview](https://visualgo.net/en/heap)
- [Big-O overview](https://www.bigocheatsheet.com/)

## 3. Implement Huffman encoding

The unfinished methods are in `file_compressor/backend/huffman_coding.py`.

- Count the frequency of each character.
- Create one leaf node for each character.
- Enqueue nodes by frequency.
- Remove the two lowest-frequency nodes and combine them into a parent node.
- Continue until one tree remains.
- Traverse the tree to generate a 0/1 code for each character.
- Encode the original text using those codes.

Use `file_compressor/tests/basic_test.py` as the starting point, and add cases for:

- A single-character input
- Repeated characters
- Equal frequencies
- Punctuation and whitespace
- Unicode text

### Concepts to learn

- Greedy algorithms
- Binary trees
- Recursion and tree traversal
- Prefix codes
- Variable-length data compression

### Resources

- [GeeksforGeeks Huffman Coding](https://www.geeksforgeeks.org/dsa/huffman-coding-greedy-algo-40/)
- [Stanford Huffman coding slides](https://stanford.edu/~trekhleb/javascript-algorithms/404.html)
- [Data compression fundamentals](https://www.prepressure.com/data-compression/algorithms)

## 4. Implement Huffman decoding

- Walk the encoded 0/1 string from the Huffman root.
- Follow left for `0` and right for `1`.
- Append a character whenever a leaf is reached.
- Reset the traversal at the root.
- Add tests for all characters in `file_compressor/tests/basic_test.py`.

Handle invalid encodings explicitly rather than allowing an index or `None` error to appear later.

### Concepts to learn

- Decoding finite-state paths
- Prefix-free codes
- Input validation

## 5. Convert the bit string to an actual binary file

The implementation should add data in bytes, not store each 0/1 as two text characters.

- Pad the final byte and track the padding length.
- Serialize the Huffman tree or frequency table needed for decompression.
- Pack bits into bytes.
- Read serialized data back into the Huffman tree.
- Test that a round trip produces the exact original bytes or text.

The design can store a frequency table in a file header or serialize the tree itself. Document the chosen format before implementation.

### Concepts to learn

- Bytes and bytearrays
- Bit shifting
- Endianness
- Binary file formats
- Checksums and file headers
- Padding

### Resources

- [Python bytes objects](https://docs.python.org/3/library/stdtypes.html#bytes)
- [Python struct module](https://docs.python.org/3/library/struct.html)
- [Python binary file I/O](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
- [Bitwise operations in Python](https://docs.python.org/3/library/operator.html)

## 6. Add a local Python API

Keep the API specific to the file compressor in `file_compressor/backend/`, separate from the shared frontend and the compression algorithm.

- Choose a lightweight Python web framework only when the algorithm and file format work. Flask is one option, not a requirement.
- Add an endpoint that accepts an uploaded file.
- Validate file type, size, and required fields.
- Run the Huffman pipeline on the uploaded content.
- Return the compressed file as a download.
- Add a decompression route or clearly document that decompression is not yet supported.
- Return JSON error responses with useful HTTP status codes.
- Run the API on the local machine; do not upload files to a hosted service.

### Concepts to learn

- HTTP routes and methods (using Flask if you choose it)
- Multipart file uploads
- Request and response objects
- Temporary storage
- HTTP status codes
- Download headers
- Server-side error handling

### Resources

- [Flask quickstart](https://flask.palletsprojects.com/en/stable/quickstart/) (if you choose Flask)
- [Flask file uploads](https://flask.palletsprojects.com/en/stable/patterns/fileuploads/) (if you choose Flask)
- [Flask test client](https://flask.palletsprojects.com/en/stable/testing/) (if you choose Flask)
- [Flask response API](https://flask.palletsprojects.com/en/stable/api/#flask.Response) (if you choose Flask)

## 7. Build the shared front end

The shared page currently has no controls in `frontend/index.html`. Keep it reusable so later projects can add their own views without moving the algorithms into browser code.

- Add an accessible file input and compression button.
- Use `fetch` or `XMLHttpRequest` to call the local Python API.
- Display upload progress or a loading state.
- Handle success by downloading the returned file.
- Display clear error messages for invalid files and server failures.
- Add a decompression control only after a matching backend route exists.

### Concepts to learn

- HTML forms and file inputs
- JavaScript modules and events
- Fetch API
- Blob responses
- Browser downloads
- Accessibility
- Responsive CSS

### Resources

- [MDN HTML file input](https://developer.mozilla.org/docs/Web/HTML/Element/input/file)
- [MDN Fetch API](https://developer.mozilla.org/docs/Web/API/Fetch_API)
- [MDN Blob](https://developer.mozilla.org/docs/Web/API/Blob)
- [MDN creating object URLs](https://developer.mozilla.org/docs/Web/API/URL/createObjectURL)
- [MDN accessible forms](https://developer.mozilla.org/docs/Learn_web_development/Core/Forms)

## 8. Add end-to-end tests

- Test encoding and decoding independently.
- Test priority queue operations independently.
- Test the file handler for real binary round trips.
- Test Flask routes with a Flask test client.
- Test browser behavior manually with several file types.
- Compare original and decompressed file hashes.

### Concepts to learn

- Test boundaries
- Fixtures
- Integration tests
- Deterministic tests
- Test coverage

### Resources

- [Python unittest mock](https://docs.python.org/3/library/unittest.mock.html)
- [pytest documentation](https://docs.pytest.org/)
- [Flask testing](https://flask.palletsprojects.com/en/stable/testing/)

## 9. Final quality and documentation

- Measure whether compression actually reduces file size.
- Add a clear explanation of when Huffman coding helps and when it may not.
- Record the file format version and limits.
- Separate pure compression logic from Flask and browser code.
- Replace placeholder or generated test methods with meaningful assertions.
- Document local setup and example API requests.
- Remove generated cache folders if they are tracked or no longer needed.

### Optional extensions

- Compress binary files rather than only text.
- Add a progress indicator for large files.
- Add drag-and-drop uploads.
- Add a size and compression-ratio preview.
- Save the frequency table in a compact binary header.
- Compare Huffman coding with a standard library format such as gzip.

## Suggested task order

1. Fix and test `PriorityQueue`.
2. Implement and test character-frequency counting.
3. Build and test the Huffman tree.
4. Implement encoding and decoding.
5. Add binary packing and unpacking.
6. Implement the Flask upload/download route.
7. Build the browser form and download flow.
8. Add integration tests and round-trip file tests.
9. Document usage, limits, and performance.
