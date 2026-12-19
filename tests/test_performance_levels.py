

from utils.performance_levels import validate_performance_level


def test_valid_ee():
    assert validate_performance_level("EE")


def test_valid_me():
    assert validate_performance_level("ME")

def test_valid_ae():
    assert validate_performance_level("AE")

def test_valid_be():
    assert validate_performance_level("BE")

def test_lowercase_level():
    assert validate_performance_level("ee")

def test_invalid_level():
    assert not validate_performance_level("A")

def test_empty_level():
    assert not validate_performance_level("")

def test_non_string_level():
    assert not validate_performance_level(None)
    