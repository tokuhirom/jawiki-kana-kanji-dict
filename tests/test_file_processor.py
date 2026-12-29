from jawiki.file_processor import FileProcessor


def upper_worker(chunk):
    return [line.strip().upper() for line in chunk]


def test_run_keeps_input_order(tmp_path):
    src = tmp_path / "src.txt"
    src.write_text("".join(f"line{i}\n" for i in range(50000)), encoding="utf-8")
    results = []
    FileProcessor().run(str(src), upper_worker, results.append)
    assert results == [f"LINE{i}" for i in range(50000)]
