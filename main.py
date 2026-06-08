import os
from src.huffman import HuffmanCoding

def calculate_ratio(original, compressed):
    o_size = os.path.getsize(original)
    c_size = os.path.getsize(compressed)
    ratio = (1 - (c_size / o_size)) * 100
    print(f"\n--- Compression Report ---")
    print(f"Original Size: {o_size} bytes")
    print(f"Compressed Size: {c_size} bytes")
    print(f"Space Saved: {ratio:.2f}%")

def main():
    print("=======================================")
    print("   Dynamic File Compression Utility    ")
    print("=======================================")
    
    # Ensure directories exist
    os.makedirs("input_files", exist_ok=True)
    os.makedirs("compressed_files", exist_ok=True)
    os.makedirs("decompressed_files", exist_ok=True)

    # We will automatically run the simulation to show that it works
    # without waiting for interactive input, which makes it easier to run
    # in an automated terminal environment.
    
    demo_file = "input_files/demo.txt"
    print(f"Creating a sample file: {demo_file}...")
    with open(demo_file, "w") as f:
        f.write("This is a massive text file for the Dynamic File Compression Utility! " * 100)
    
    print("\n[Auto-Running Simulation]")
    h = HuffmanCoding(demo_file)
    comp_file = "compressed_files/demo.bin"
    decomp_file = "decompressed_files/demo_recovered.txt"
    
    # 1. Compress
    print("Starting compression...")
    h.compress(comp_file)
    
    # 2. Show Results
    calculate_ratio(demo_file, comp_file)
    
    # 3. Decompress
    print("\nStarting decompression...")
    h.decompress(comp_file, decomp_file)
    
    print("\nDone! Check the 'compressed_files' and 'decompressed_files' directories.")

if __name__ == "__main__":
    main()
