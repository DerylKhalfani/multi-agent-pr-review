from multi_agent_pr.parser import trim_text


def test_trim_short_text():
    assert trim_text("Check test") == "Check test"


def test_trim_long_text():
    trimmed_text = trim_text("Hello\n"* 50)

    assert "10 lines removed" in trimmed_text


def test_trim_exact_forty_lines():
    trimmed_text = trim_text("Hello\n"* 40)

    assert "0 lines removed" not in trimmed_text