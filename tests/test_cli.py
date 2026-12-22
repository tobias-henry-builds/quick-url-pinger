from url_pinger.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_0e6bc5():
    raw = [" echo ", "orbit\n", "  ", "bravo"]
    assert process_data(raw) == ["echo", "orbit", "bravo"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
