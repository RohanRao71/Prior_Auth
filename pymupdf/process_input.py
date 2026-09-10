import extract_text,extract_headers,partition

print("Started pymupdf processing approach")
try:
    extract_text.main()
    print("Extracted blocks from all documents")
except:
    print("Text extraction failed")
    exit()
try:
    extract_headers.main()
    print("Created structure tree for all documents")
except:
    print("Header extraction failed")
    exit()

try:
    partition.main()
    print("Created units based on section")
except:
    print("Unit creation failed")
    exit()
print("Finished processing")
