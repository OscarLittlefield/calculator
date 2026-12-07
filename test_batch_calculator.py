from batch_calculator import process_calculation
import pytest

def test_process_calculation_add():
	assert process_calculation("add", "4", "6") == ("OK", 10, "")

def test_process_calculation_subtract():
	assert process_calculation("subtract", "7", "2") == ("OK", 5, "")

def test_process_calculation_multiply():
	assert process_calculation("multiply", "2", "3") == ("OK", 6, "")

def test_process_calculation_divide():
	assert process_calculation("divide", "9", "3") == ("OK", 3, "")

def test_process_calculation_negatives_decimals_and_whitespace():
	assert process_calculation("  add  ", " -8 ", " 3 ") == ("OK", -5, "")
	assert process_calculation("subtract", "-4.5", "-1.5") == ("OK", pytest.approx(-3.0), "")
	assert process_calculation("multiply", " 2.5 ", " 4 ") == ("OK", pytest.approx(10.0), "")
	assert process_calculation(" divide ", " 7.5 ", " 2.5 ") == ("OK", pytest.approx(3.0), "")


def test_process_calculation_error_codes():
	assert process_calculation("ADD", "2", "3") == ("ERROR", "", "UNKNOWN_OPERATION")
	assert process_calculation("unknown", "2", "3") == ("ERROR", "", "UNKNOWN_OPERATION")
	assert process_calculation("add", "", "3") == ("ERROR", "", "INVALID_NUMBER")
	assert process_calculation("add", "2", "abc") == ("ERROR", "", "INVALID_NUMBER")
	assert process_calculation("divide", "8", "0") == ("ERROR", "", "DIVISION_BY_ZERO")


def test_process_calculation_error_priority():
	assert process_calculation("bogus", "abc", "0") == ("ERROR", "", "UNKNOWN_OPERATION")
	assert process_calculation("divide", "abc", "0") == ("ERROR", "", "INVALID_NUMBER")
	assert process_calculation("divide", "8", "xyz") == ("ERROR", "", "INVALID_NUMBER")