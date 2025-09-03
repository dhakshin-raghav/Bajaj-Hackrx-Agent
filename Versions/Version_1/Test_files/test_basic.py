#!/usr/bin/env python3
"""
Basic test script to check if PDF parsing and embedding work
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from parser import parse_pdf_from_url
from embedder import build_faiss_index
from retriever import retrieve_chunks

def test_basic_functionality():
    print("Testing basic functionality...")
    
    # Test PDF parsing
    print("1. Testing PDF parsing...")
    try:
        url = "https://hackrx.blob.core.windows.net/assets/policy.pdf?sv=2023-01-03&st=2025-07-04T09%3A11%3A24Z&se=2027-07-05T09%3A11%3A00Z&sr=b&sp=r&sig=N4a9OU0w0QXO6AOIBiu4bpl7AXvEZogeT%2FjUHNO7HzQ%3D"
        chunks = parse_pdf_from_url(url)
        print(f"   ✓ Successfully parsed PDF: {len(chunks)} chunks extracted")
        print(f"   ✓ First chunk preview: {chunks[0][:100]}...")
    except Exception as e:
        print(f"   ✗ PDF parsing failed: {e}")
        return False
    
    # Test embedding
    print("2. Testing embedding...")
    try:
        index, texts = build_faiss_index(chunks)
        print(f"   ✓ Successfully built FAISS index with {len(texts)} texts")
    except Exception as e:
        print(f"   ✗ Embedding failed: {e}")
        return False
    
    # Test retrieval
    print("3. Testing retrieval...")
    try:
        test_question = "What is the grace period for premium payment?"
        top_chunks = retrieve_chunks(index, texts, test_question)
        print(f"   ✓ Successfully retrieved {len(top_chunks)} relevant chunks")
        print(f"   ✓ Top chunk preview: {top_chunks[0][:100]}...")
    except Exception as e:
        print(f"   ✗ Retrieval failed: {e}")
        return False
    
    print("\n✅ All basic functionality tests passed!")
    return True

if __name__ == "__main__":
    test_basic_functionality() 