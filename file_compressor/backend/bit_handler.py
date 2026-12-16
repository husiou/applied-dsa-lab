class BitHandler:
    @staticmethod
    def pack(bit_string: str) -> tuple[bytes, int]:
        padding_bits = -len(bit_string) % 8 # negative modulo results in pos output in py
        padded = bit_string + ("0" * padding_bits)

        byte_values = []

        for i in range(0, len(padded), 8):
            byte_values.append(int(padded[i : i + 8], 2))

        return bytes(byte_values) , padding_bits
    @staticmethod
    def unpack(data: bytes, padding_bits: int) -> str:
        unpacked = ""

        for byte in data:
            byte_as_binary = format(byte, "08b")
            unpacked += byte_as_binary

        if padding_bits > 0:
            bit_string = bit_string[:-padding_bits]
        return unpacked