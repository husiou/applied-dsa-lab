from unittest import TestCase
from file_compressor.backend.huffman_node import HuffmanNode
from file_compressor.backend.huffman_coding import HuffmanCoding


class TestHuffmanCoding(TestCase):
    def test_encode_decode(self):
        text = "computer"
        tree, encoded = HuffmanCoding.encode(text)
        decoded = HuffmanCoding.decode(tree, encoded)

        self.assertEqual(text, decoded)

    def test_single_character_encode_decode(self):
        text = "aaaa"
        tree, encoded = HuffmanCoding.encode(text)

        self.assertEqual("0000", encoded)
        self.assertEqual(text, HuffmanCoding.decode(tree, encoded))

    def test_invalid_bit_decode(self):
        left = HuffmanNode("A", 1)
        right = HuffmanNode("B", 1)

        root = HuffmanNode(None, 2, left, right)

        self.assertRaises(ValueError, HuffmanCoding.decode, root, "x")
    def test_gen_pri_queue(self):
        test = "banana"
        res = HuffmanCoding._generate_priority_queue( test)
        actual = []
        while not res.is_empty():
            node = res.dequeue()
            actual.append((node.value, node.weight))
        self.assertEqual([("b", 1), ("n", 2), ("a", 3)], actual, "gen pri queue function doesn't work")

    def test_gen_huffman_tree(self):
        pqueue = HuffmanCoding._generate_priority_queue("aaaabbc")
        root = HuffmanCoding._generate_huffman_tree(pqueue)

        self.assertIsNone(root.value)
        self.assertEqual(7, root.weight)
        self.assertEqual(3, root.left.weight)
        self.assertEqual(4, root.right.weight)
        self.assertEqual("c", root.left.left.value)
        self.assertEqual(1, root.left.left.weight)
        self.assertEqual("b", root.left.right.value)
        self.assertEqual(2, root.left.right.weight)
        self.assertEqual("a", root.right.value)

    def test_char_codes(self):
        a = HuffmanNode("A", 2)
        b = HuffmanNode("B", 1)
        c = HuffmanNode("C", 2)
        inner = HuffmanNode(None, 3, b, c)
        root = HuffmanNode(None, 5, a, inner)

        char_codes = HuffmanCoding._get_char_codes(root)
        self.assertEqual({"A": "0", "B": "10", "C": "11"}, char_codes)
