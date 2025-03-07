from formatter import format_markdown


def test_basic_cleanup():
    src = (
        "Text with  two spaces.   \n\n" 
        "```python\n" 
        "    x = 1\n\n\n" 
        "```\n"
    )
    out = format_markdown(src)
    assert "  \n" not in out.rstrip("\n")
    assert out.count("\n\n\n") == 0

