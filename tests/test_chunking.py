
from app import chunk_pages

def test_chunk_pages_basic():
    pages = [
        ("file.pdf", 1, "A" * 1000),
        ("file.pdf", 2, "B" * 1000),
        ("file.pdf", 3, "C" * 1000),
    ]

    chunks = chunk_pages(pages)

    assert len(chunks) >= 1
    assert isinstance(chunks[0][0], str)
    assert isinstance(chunks[0][1], list)
