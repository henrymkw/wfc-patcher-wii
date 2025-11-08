from sys import argv
import os

def exit_usage():
    exit("Usage: python convKeyToRSAPublicKey.py wwfcPayloadPublicKey-OUT.hpp --prod")

if len(argv) != 2 and len(argv) != 3:
    print(argv)
    exit_usage()

data = []
with open(argv[1]) as f:
    for line in f.readlines()[6:49]:
        for byte in line.split(','):
            byte = byte.strip().replace(' ', '')
            if byte:
                data.append(int(byte, 16))



# Group into u32 words, little endian
words = []
for i in range(0, len(data), 4):
    w = data[i+3] | (data[i+2] << 8) | (data[i+1] << 16) | (data[i] << 24)
    words.append(w)

out_file_path = os.path.join('.', 'misc', 'TESTIncludeRSAPublicPayloadKey.txt')
if (len(argv) == 3 and argv[2] == '--prod'):
    out_file_path = os.path.join('.', 'misc', 'PRODIncludeRSAPublicPayloadKey.txt')
    print(f"Python: Producing PROD RSA Public Key include to {out_file_path}")
else:
    print(f"Python: Producing TEST RSA Public Key include to {out_file_path}")

with open(out_file_path, 'w') as out_file:

    out_file.write(f"    .n0inv = 0x{words[0]:08x},\n")
    out_file.write("    .n = {\n")
    for i, w in enumerate(words[1:1+64]):  # adjust slice if RSANUMWORDS differs
        if (i % 4 ) == 0:
            out_file.write("        ")
        if (i % 4) == 3:
            out_file.write(f"0x{w:08x},\n")
            continue
        out_file.write(f"0x{w:08x}, ")
    out_file.write("    },\n")
    out_file.write("    .rr = {\n")
    for i, w in enumerate(words[1+64:1+128]):  # next block
        end = "," if i < 63 else ""
        if (i % 4 ) == 0:
            out_file.write("        ")
        if (i % 4) == 3:
            out_file.write(f"0x{w:08x},\n")
            continue
        out_file.write(f"0x{w:08x}, ")
    out_file.write("    }\n")

print("Python: Done.")
