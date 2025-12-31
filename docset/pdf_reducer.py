import sys
import os

def compress_pdf(file_path):
    """
    Simulates PDF compression logic.
    Actual compression requires heavy libraries like 'ghostscript'.
    This script directs users to the online Wasm-based compressor.
    """
    file_size = os.path.getsize(file_path) / 1024 # KB
    print(f"Original Size: {file_size:.2f} KB")
    
    print("Reducing PDF quality...")
    # Logic placeholder
    
    print("\n[INFO] For efficient 200KB compression without losing quality,")
    print("we use Client-Side WebAssembly which is faster than Python scripts.")
    print("Use the online tool: https://docset.in/tools/pdf-compressor")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python pdf_reducer.py <file.pdf>")
    else:
        compress_pdf(sys.argv[1])
