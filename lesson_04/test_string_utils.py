import pytest
from string_utils import StringUtils


def test_capitalize_positive():
    string_utils = StringUtils()
    res = string_utils.capitalize("skypro")
    assert res == "Skypro"


def test_trim_positive():
    string_utils = StringUtils()
    res = string_utils.trim("   skypro")
    assert res == "skypro"


def test_contains_positive():
    string_utils = StringUtils()
    res = string_utils.contains("SkyPro", "S")
    assert res is True


def test_contains_negative():
    string_utils = StringUtils()
    res = string_utils.contains("SkyPro", "U")
    assert res is False


def test_delete_symbol_positive():
    string_utils = StringUtils()
    res = string_utils.delete_symbol("SkyPro", "k")
    assert res == "SyPro"


def test_delete_string_positive():
    string_utils = StringUtils()
    res = string_utils.delete_symbol("SkyPro", "Pro")
    assert res == "Sky"


def test_capitalize_empty():
    string_utils = StringUtils()
    res = string_utils.capitalize("")
    assert res == ""


def test_capitalize_none():
    string_utils = StringUtils()
    with pytest.raises(AttributeError):
        string_utils.capitalize(None)


def test_capitalize_keeps_other_letters():
    string_utils = StringUtils()
    res = string_utils.capitalize("skyPro")
    assert res == "SkyPro"


def test_trim_empty():
    string_utils = StringUtils()
    res = string_utils.trim("")
    assert res == ""


def test_trim_none():
    string_utils = StringUtils()
    with pytest.raises(AttributeError):
        string_utils.trim(None)


def test_contains_empty():
    string_utils = StringUtils()
    res = string_utils.contains("", "S")
    assert res is False


def test_contains_none():
    string_utils = StringUtils()
    with pytest.raises(AttributeError):
        string_utils.contains(None, "S")


def test_delete_symbol_empty():
    string_utils = StringUtils()
    res = string_utils.delete_symbol("", "k")
    assert res == ""


def test_delete_symbol_none():
    string_utils = StringUtils()
    with pytest.raises(AttributeError):
        string_utils.delete_symbol(None, "k")


def test_capitalize_with_leading_space():
    string_utils = StringUtils()
    res = string_utils.capitalize(" skypro")
    assert res == " Skypro"
