import subprocess


def test_example_output():
    result = subprocess.run(
        ["python", "src/main.py", "data/example.in"],
        capture_output=True,
        text=True,
        check=True
    )

    expected = (
        "FIFO : 9\n"
        "LRU : 10\n"
        "OPTFF : 7\n"
    )

    assert result.stdout == expected
