from enum import IntEnum, unique

@unique
class dimension_line_type(IntEnum):
    """dimension line type

    Examples:
        >>> cadwork.dimension_line_type.invalid
        invalid
    """

    invalid = -1
    """Not a line type: returned for an invalid or non-dimension id, rejected by setters."""
    none = 0
    """The line is not drawn; valid for anchor and trace lines only, rejected for the dimension line."""
    solid = 1
    """The line is drawn solid."""
    dashed = 2
    """The line is drawn dashed."""

    def __int__(self) -> int:
        return self.value
