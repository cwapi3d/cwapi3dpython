from enum import IntEnum, unique

@unique
class dimension_unit(IntEnum):
    """dimension unit

    Examples:
        >>> cadwork.dimension_unit.invalid
        invalid
    """

    invalid = -1
    """Not a unit: returned for an invalid or non-dimension id, rejected by setters."""
    millimeter = 0
    """Millimeter, e.g. `1250`."""
    centimeter = 1
    """Centimeter, e.g. `125`."""
    meter = 2
    """Meter, e.g. `1.25`."""
    meter_centimeter_millimeter = 3
    """Meter with centimeters and superscript millimeters (`m.cm^mm`)."""
    feet_inch_fraction = 4
    """Feet and inch with fraction, e.g. `1'-3 1/2"`."""
    feet_inch_decimal = 5
    """Feet and decimal inch, e.g. `1'-3.50"`."""
    inch_fraction = 6
    """Inch with fraction, e.g. `15 1/2"`."""
    inch_decimal = 7
    """Decimal inch, e.g. `15.50"`."""
    decimal_feet = 8
    """Decimal feet, e.g. `1.290'`."""
    feet = 9
    """Feet."""

    def __int__(self) -> int:
        return self.value
