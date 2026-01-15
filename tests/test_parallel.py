from app import parallel_summarize

def test_parallel_summarize_partial_failure(mocker):
    def fake_summarize(idx, text):
        if idx == 1:
            raise RuntimeError("fail")
        return idx, "summary"

    mocker.patch("app.summarize_chunk", side_effect=fake_summarize)

    chunks = [
        ("text1", ["src1"]),
        ("text2", ["src2"]),
        ("text3", ["src3"])
    ]

    summaries = parallel_summarize(chunks)

    assert len(summaries) == 3
    assert summaries[0] == "summary"
    assert "ERROR" in summaries[1]