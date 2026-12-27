from multi_agent_pr.parser import trim_text, parse_notebook



def test_trim_short_text():
    assert trim_text("Check test") == "Check test"


def test_trim_long_text():
    trimmed_text = trim_text("Hello\n"* 50)

    assert "10 lines removed" in trimmed_text


def test_trim_exact_forty_lines():
    trimmed_text = trim_text("Hello\n"* 40)

    assert "0 lines removed" not in trimmed_text


def test_first_cell_is_code():
    dictionary = parse_notebook("test_notebook/test_sample.ipynb")

    assert dictionary[0]["cell_type"] == "code"


def test_out_of_order_counts():
    dictionary = parse_notebook("test_notebook/out_of_order.ipynb")

    assert dictionary[0]["execution_count"] == 2
    assert dictionary[1]["execution_count"] == 1


def test_html_parser():
    dictionary = parse_notebook("test_notebook/charts.ipynb")

    assert "text/html" in dictionary[1]["outputs"][0]["data"]


def test_charts_parser():
    dictionary = parse_notebook("test_notebook/charts.ipynb")

    assert "image" in dictionary[0]["outputs"][0]



