from unittest import TestCase
from file_compressor.backend.huffman_coding import HuffmanCoding


class TestHuffmanCoding(TestCase):
    def test_encode_decode(self):
        text = "computer"
        tree, encoded = HuffmanCoding.encode(text)
        decoded = HuffmanCoding.decode(tree, encoded)

        self.assertEqual(text, decoded)
    def test_gen_pri_queue(self):
        test = "banana"
        res = HuffmanCoding._generate_priority_queue( test)
        actual = []
        while not res.is_empty():
            node = res.dequeue()
            actual.append((node.value, node.weight))
        self.assertEqual([("b", 1), ("n", 2), ("a", 3)], actual, "gen pri queue function doesn't work")