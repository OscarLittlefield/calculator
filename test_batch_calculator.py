from batch_calculator import process_calculation, validate
import pytest

def test_validate_types():
    assert validate("10") == 10
    assert validate("-3") == -3
    assert validate("2.5") == 2.5
    assert validate("") is None
    assert validate("abc") is None

def test_process_calculation_add():
    assert process_calculation("add", "4", "6") == ("OK", 10, "")

def test_process_calculation_subtract():
    assert process_calculation("subtract", "10", "3") == ("OK", 7, "")

def test_process_calculation_multiply():
    assert process_calculation("multiply", "3", "4") == ("OK", 12, "")

def test_process_calculation_divide():
    assert process_calculation("divide", "9", "2") == ("OK", 4.5, "")

def test_process_calculation_floats():
    assert process_calculation("add", "1.5", "2.5") == ("OK", 4.0, "")

def test_process_calculation_negatives():
    assert process_calculation("add", "-5", "3") == ("OK", -2, "")

def test_process_calculation_whitespace():
    assert process_calculation("  add  ", "  4  ", "  6  ") == ("OK", 10, "")

def test_process_calculation_unknown_operation():
    assert process_calculation("modulo", "10", "3") == ("ERROR", "", "UNKNOWN_OPERATION")

def test_process_calculation_invalid_number():
    assert process_calculation("add", "bad", "6") == ("ERROR", "", "INVALID_NUMBER")
    assert process_calculation("add", "4", "") == ("ERROR", "", "INVALID_NUMBER")

def test_process_calculation_division_by_zero():
    assert process_calculation("divide", "10", "0") == ("ERROR", "", "DIVISION_BY_ZERO")

def test_process_calculation_error_order():
    assert process_calculation("power", "bad", "0") == ("ERROR", "", "UNKNOWN_OPERATION")
    assert process_calculation("divide", "bad", "0") == ("ERROR", "", "INVALID_NUMBER")

@pytest.mark.parametrize("operation, a, b, expected", [
    ("divide", "4", "2", 2),
    ("add", "5", "2", 7),
    ("subtract", "5", "9", -4),
    ("multiply", "2", "6", 12),
])

def test_smoke(operation, a, b, expected):
    assert process_calculation(operation, a, b)[1] == expected