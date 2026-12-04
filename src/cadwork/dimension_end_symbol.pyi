from enum import IntEnum, unique


@unique
class dimension_end_symbol(IntEnum):
    """dimension end symbol

    Examples:
        >>> cadwork.dimension_end_symbol.invalid
        invalid
    """
    invalid = -1
    """Not an end symbol: returned for an invalid or non-dimension id, rejected by setters."""
    none = 0
    """No end symbol; the dimension line ends plainly."""
    arrow_open = 1
    """Open arrow (two strokes)."""
    arrow_hollow = 2
    """Closed, unfilled arrow."""
    arrow_filled = 3
    """Closed, filled arrow."""
    slash = 4
    """Oblique slash (architectural tick)."""
    circle = 5
    """Circle."""

    def __int__(self) -> int:
        return self.value
