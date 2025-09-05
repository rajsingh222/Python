# def hex_dump_sector(binary_data: bytes, bytes_per_line: int = 16) -> str:
#     """
#     Converts binary data to a human-readable hex dump.

#     Args:
#         binary_data (bytes): Raw binary data.
#         bytes_per_line (int): Number of bytes to display per line (default is 16).

#     Returns:
#         str: Formatted hex dump as a string.
#     """
#     if not isinstance(binary_data, bytes):
#         raise ValueError("Input must be a bytes object.")

#     lines = []
#     for offset in range(0, len(binary_data), bytes_per_line):
#         chunk = binary_data[offset:offset + bytes_per_line]
#         hex_part = ' '.join(f"{b:02X}" for b in chunk)
#         ascii_part = ''.join(chr(b) if 32 <= b <= 126 else '.' for b in chunk)
#         lines.append(f"{offset:08X}  {hex_part:<{bytes_per_line*3}}  |{ascii_part}|")

#     return '\n'.join(lines)


# # Example Usage:
# if __name__ == "__main__":
#     file_path = r"C:\Priyanshu\sppl\sector_1228.bin"  # <-- use raw string
#     with open(file_path, "rb") as f:
#         sector_data = f.read()  # read entire file

#     hex_output = hex_dump_sector(sector_data)
#     print(hex_output)

def main(a,b,c):
    return a+b+c

print(main(1,2,3))
print(main(4,5))
print(main(4))
