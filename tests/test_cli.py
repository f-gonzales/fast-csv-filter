from csv_filter.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_3f7b17():
    raw = [" relay ", "bravo\n", "  ", "nord"]
    assert process_data(raw) == ["relay", "bravo", "nord"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
