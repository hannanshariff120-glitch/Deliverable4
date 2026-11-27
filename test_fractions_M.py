import pytest
from Fractions import Fraction


def test_fraction_comparisons():
    """Tests if the comparison-methods work as intended"""
    fract1 = Fraction(2, 3)
    fract2 = Fraction(4, 6)
    fract3 = Fraction(1, 2)

    assert fract1 == fract2
    assert fract2 == fract1

    assert fract1 != fract3
    assert fract3 != fract1

    assert fract2 > fract3
    assert fract3 < fract2

    assert fract2 >= fract3
    assert fract3 <= fract2

    assert fract2 >= fract1
    assert fract2 <= fract1


def test_formatting_outputs():
    """Tests if the __str__()- and __repr__()-method gives the expected strings"""
    fract = Fraction(1, 2)
    assert str(fract) == "1 / 2"
    assert repr(fract) == "Fraction(1, 2)"


def test_addition_same_denominator():
    """Tests if the addition of fractions with the same denominator give the expected result"""
    fract1 = Fraction(1, 3)
    fract2 = Fraction(2, 3)

    result = fract1 + fract2
    expected_result = Fraction(3, 3)

    assert result == expected_result


def test_addition_different_denominator():
    """Tests if the addition of fractions with the different denominators give the expected result"""
    fract1 = Fraction(1, 3)
    fract2 = Fraction(2, 4)

    result = fract1 + fract2
    expected_result = Fraction(10, 12)

    assert result == expected_result


def test_subtraction_same_denominator():
    """Tests if the subtraction of fractions with the same denominator give the expected result"""
    fract1 = Fraction(1, 3)
    fract2 = Fraction(2, 3)

    result = fract1 - fract2
    expected_result = Fraction(-1, 3)

    assert result == expected_result


def test_subtraction_different_denominator():
    """Tests if the subtraction of fractions with the different denominators give the expected result"""
    fract1 = Fraction(1, 3)
    fract2 = Fraction(2, 4)

    result = fract1 - fract2
    expected_result = Fraction(-2, 12)

    assert result == expected_result


def test_negative_denominator():
    """Tests that the the right error-code is given when an invalid denominator (>= 0) is given"""
    with pytest.raises(ValueError):
        Fraction(1, -3)


def test_float_values():
    """Tests that the the right error-code and message are given when an non-integer is set as the nominator or denominator"""
    with pytest.raises(TypeError, match="The numerator should be a integer not a any other type"):
        Fraction(1.4, 3)
    with pytest.raises(TypeError, match="The denominator should be a integer not any other type"):
        Fraction(1, 3.5)
