class BitHandler:
    @staticmethod
    def pack(bit_string: str) -> tuple[bytes, int]:
        for bit in bit_string:
            if bit != "0" and bit != "1":
                raise ValueError("bit_string must contain only 0 and 1")

        padding_bits = -len(bit_string) % 8 # negative modulo results in pos output in py
        padded = bit_string + ("0" * padding_bits)

        byte_values = []

        for i in range(0, len(padded), 8):
            byte_values.append(int(padded[i : i + 8], 2))

        return bytes(byte_values), padding_bits

    @staticmethod
    def unpack(data: bytes, padding_bits: int) -> str:
        if not isinstance(padding_bits, int) or not 0 <= padding_bits <= 7:
            raise ValueError("padding_bits must be an integer from 0 to 7")
        if padding_bits > len(data) * 8:
            raise ValueError("padding_bits cannot exceed the number of bits in data")

        unpacked = ""

        for byte in data:
            byte_as_binary = format(byte, "08b")
            unpacked += byte_as_binary

        if padding_bits > 0:
            unpacked = unpacked[:-padding_bits]
        return unpacked