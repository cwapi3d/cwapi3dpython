"""3D dimension annotations on the model.

Domain of dimension elements as first-class objects in the model:
their creation on a defined plane, the points they measure, their
formatting and orientation, and visualisation options such as
overall dimensions. Distinct from shop-drawing dimensions, which
are produced as part of 2D output.
"""

from cadwork.point_3d import point_3d
from cadwork.dimension_base_format import dimension_base_format
from cadwork.api_types import *
from cadwork.dimension_end_symbol import dimension_end_symbol
from cadwork.dimension_line_type import dimension_line_type
from cadwork.dimension_unit import dimension_unit
from cadwork.rgb_color import rgb_color

def create_dimension(
    xl: point_3d, plane_normal: point_3d, distance: point_3d, dimension_points: list[point_3d]
) -> ElementId:
    """Create a dimension element on a plane and return its element ID.

    A dimension is a 3D annotation element that shows the distances between measuring points along a
    dimension line. Each entry of dimension_points becomes a measuring point; the points are sorted
    along xl and the dimension gets the default display settings (change them afterwards with the
    `dimension_controller.set_*` functions). Right after creation the plane is oriented as if viewed
    against plane_normal, so the stored plane normal may be the reverse of the vector you passed;
    read it back with `dimension_controller.get_plane_normal()`. The display is refreshed if
    automatic refresh is enabled. Add further points with `dimension_controller.add_segment()`.

    Parameters:
        xl: Direction of the dimension line (local X of the dimension plane).
        plane_normal: Normal of the dimension plane. The plane's local Y direction is derived as the
            cross product of xl and plane_normal, so xl and plane_normal must not be parallel.
        distance: Point on the dimension line, in model coordinates (mm); it sets the line's offset
            from the measured points along the plane's local Y direction.
        dimension_points: Points to measure, in model coordinates (mm). An empty list creates a
            dimension without measuring points.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> # Create a list of dimension points
        >>> list_points = []
        >>> list_points.append(cadwork.point_3d(0., 0., 0.))
        >>> list_points.append(cadwork.point_3d(1000., 0., 0.))
        >>> list_points.append(cadwork.point_3d(2000., 500., 0.))
        >>> list_points.append(cadwork.point_3d(3000., 200., 0.))
        >>> list_points.append(cadwork.point_3d(4000., 360., 0.))
        >>> list_points.append(cadwork.point_3d(6000., 451., 0.))

        >>> # Create the dimension element
        >>> id_dimension = dc.create_dimension(
        >>>     cadwork.point_3d(1., 0., 0.),  # xl - dimension arrow direction
        >>>     cadwork.point_3d(0., 1., 0.),  # plane_normal
        >>>     cadwork.point_3d(0., 0., 500.),  # distance - offset from geometry
        >>>     list_points  # dimension_points
        >>> )

    Returns:
        The element ID of the new dimension element; 0 if the API is not available.
    """

def set_orientation(element_id_list: list[ElementId], view_dir: point_3d, view_dir_up: point_3d) -> None:
    """Orient dimension elements so that their texts read correctly from a given view.

    Use it after creating or moving dimensions so that the texts face the viewer of a given view.
    The dimension line positions are not moved; only the stored plane normal and local Y direction
    are flipped where needed: the normal is flipped so that it points against view_dir, and the
    local Y direction is flipped to match view_dir_up (the text-side sum label orientation is also
    adjusted). IDs that are invalid or not dimension elements are skipped; an empty list does
    nothing. The display is refreshed once at the end if automatic refresh is enabled.

    Parameters:
        element_id_list: List of dimension element IDs, e.g. returned by
            `dimension_controller.create_dimension()`.
        view_dir: Viewing direction of the view the dimensions are read from (pointing from the
            viewer into the model).
        view_dir_up: Up direction of that view.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        ... # read the dimension from the front (looking along +Y), Z up
        >>> dc.set_orientation([dim_id], cadwork.point_3d(0., 1., 0.), cadwork.point_3d(0., 0., 1.))
    """

def add_segment(element_id: ElementId, segment: point_3d) -> None:
    """Add a measuring point to a dimension element.

    The new point is added to the existing points and all points are re-sorted, so a new dimension
    measure appears between the neighbouring points. It adds a free point only; it does not attach
    to element geometry. Does nothing if element_id is invalid or not a dimension. The display is
    refreshed if automatic refresh is enabled. Read the points back with
    `dimension_controller.get_dimension_points()`.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.
        segment: Point to add, in model coordinates (mm).

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.add_segment(dim_id, cadwork.point_3d(1000., 0., 0.))
        >>> print(dc.get_segment_count(dim_id))
    """

def set_precision(element_id_list: list[ElementId], precision: UnsignedInt) -> None:
    """Set the number of decimal places shown in dimension texts.

    The value is stored in the display settings of each dimension and applies to all its texts. IDs
    that are invalid or not dimension elements are skipped; an empty list does nothing. The display
    is refreshed once at the end if automatic refresh is enabled.

    Parameters:
        element_id_list: List of dimension element IDs, e.g. returned by
            `dimension_controller.create_dimension()`.
        precision: Number of decimal places (non-negative integer), e.g. 0 for whole millimetres.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000.5, 0., 0.)],
        ... )
        >>> dc.set_precision([dim_id], 1)
    """

def set_text_size(element_id_list: list[ElementId], text_size: float) -> None:
    """Set the text size of dimension elements.

    The value is stored in the display settings of each dimension. A value that is not greater than
    0 (or NaN) is rejected: no element is changed and no exception is raised. IDs that are invalid
    or not dimension elements are skipped; an empty list does nothing. The display is refreshed once
    at the end if automatic refresh is enabled. Read the value back with
    `dimension_controller.get_text_size()`.

    Parameters:
        element_id_list: List of dimension element IDs, e.g. returned by
            `dimension_controller.create_dimension()`.
        text_size: Text size in mm; must be greater than 0.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_text_size([dim_id], 100.)
    """

def set_line_thickness(element_id_list: list[ElementId], thickness: float) -> None:
    """Set the line thickness of dimension elements.

    The value is stored in each dimension and applies to its dimension and extension lines. IDs that
    are invalid or not dimension elements are skipped; an empty list does nothing. The display is
    refreshed once at the end if automatic refresh is enabled. Set the line color with
    `dimension_controller.set_line_color()`.

    Parameters:
        element_id_list: List of dimension element IDs, e.g. returned by
            `dimension_controller.create_dimension()`.
        thickness: Line thickness value.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_line_thickness([dim_id], 2.)
    """

def set_total_dimension(element_id_list: list[ElementId], total: bool) -> None:
    """Show or hide the overall (total) dimension of dimension elements.

    The overall dimension is one extra measure spanning from the first to the last measuring point.
    IDs that are invalid or not dimension elements are skipped; an empty list does nothing. The
    display is refreshed once at the end if automatic refresh is enabled. Read the state back with
    `dimension_controller.get_total_dimension()`.

    Parameters:
        element_id_list: List of dimension element IDs, e.g. returned by
            `dimension_controller.create_dimension()`.
        total: True to show the overall dimension, False to hide it.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_total_dimension([dim_id], True)
        >>> print(dc.get_total_dimension(dim_id))
    """

def set_text_color(element_id_list: list[ElementId], color_id: ColorId) -> None:
    """Set the text color of dimension elements.

    The color number is converted to the RGB value of the cadwork color palette and stored in each
    dimension. IDs that are invalid or not dimension elements are skipped; an empty list does
    nothing. The display is refreshed once at the end if automatic refresh is enabled. Use
    `dimension_controller.set_line_color()` for the lines.

    Parameters:
        element_id_list: List of dimension element IDs, e.g. returned by
            `dimension_controller.create_dimension()`.
        color_id: cadwork color number from the color palette, e.g. 3.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_text_color([dim_id], 3)
    """

def set_line_color(element_id_list: list[ElementId], color_id: ColorId) -> None:
    """Set the line color of dimension elements.

    The color number is converted to the RGB value of the cadwork color palette and stored in each
    dimension. IDs that are invalid or not dimension elements are skipped; an empty list does
    nothing. The display is refreshed once at the end if automatic refresh is enabled. Use
    `dimension_controller.set_text_color()` for the texts.

    Parameters:
        element_id_list: List of dimension element IDs, e.g. returned by
            `dimension_controller.create_dimension()`.
        color_id: cadwork color number from the color palette, e.g. 5.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_line_color([dim_id], 5)
    """

def set_default_anchor_length(element_id_list: list[ElementId], length: float) -> None:
    """Set the default anchor length of dimension elements.

    Anchors are the extension lines that connect each measuring point to the dimension line; this
    sets their default length. The anchors are recomputed immediately. IDs that are invalid or not
    dimension elements are skipped; an empty list does nothing. The display is refreshed once at the
    end if automatic refresh is enabled. Read the value back with
    `dimension_controller.get_default_anchor_length()`.

    Parameters:
        element_id_list: List of dimension element IDs, e.g. returned by
            `dimension_controller.create_dimension()`.
        length: Anchor length in model units (mm).

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_default_anchor_length([dim_id], 50.)
        >>> print(dc.get_default_anchor_length(dim_id))
    """

def set_distance(element_id_list: list[ElementId], distance: point_3d) -> None:
    """Set the offset of the dimension line from the measured points.

    The given point is projected onto the dimension's own plane before it is stored, so only its
    in-plane position matters. IDs that are invalid or not dimension elements are skipped; an empty
    list does nothing. The display is refreshed once at the end if automatic refresh is enabled.
    Read the value back with `dimension_controller.get_distance()`.

    Parameters:
        element_id_list: List of dimension element IDs, e.g. returned by
            `dimension_controller.create_dimension()`.
        distance: Point on the dimension line, in model coordinates (mm); it is projected onto the
            dimension plane.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_distance([dim_id], cadwork.point_3d(0., 300., 500.))
        >>> print(dc.get_distance(dim_id))
    """

def shift_distance_and_texts(element_id_list: list[ElementId], shifted: bool) -> None:
    """Mark the distance and texts of dimension elements as shifted or not shifted.

    Sets the moved-text flag of the dimension's labeling; there is no getter for it in this module.
    IDs that are invalid or not dimension elements are skipped; an empty list does nothing. The
    display is refreshed once at the end if automatic refresh is enabled. The function does not move
    any text itself; it only stores the flag.

    Parameters:
        element_id_list: List of dimension element IDs, e.g. returned by
            `dimension_controller.create_dimension()`.
        shifted: True to mark the texts as moved, False to clear the flag.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.shift_distance_and_texts([dim_id], True)
    """

def get_dimension_points(element_id: ElementId) -> list[point_3d]:
    """Get the measuring points of a dimension element.

    Returns one point per measuring point, in segment order (the sorted order along the dimension).
    For measuring points attached to an element edge, one point per edge is returned (the point on
    the dimension line side, not on the edge), so the list can be shorter than
    `dimension_controller.get_segment_count()`. Returns an empty list if element_id is invalid or
    not a dimension. Add points with `dimension_controller.add_segment()`.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> for point in dc.get_dimension_points(dim_id):
        ...     print(point.x, point.y, point.z)

    Returns:
        List of point_3d in model coordinates (mm), in segment order; empty list on failure.
    """

def get_default_anchor_length(element_id: ElementId) -> float:
    """Get the default anchor length of a dimension element.

    Anchors are the extension lines between the measuring points and the dimension line. Set the
    value with `dimension_controller.set_default_anchor_length()`. Returns 0.0 for invalid IDs and
    non-dimension elements, which is indistinguishable from an actual length of 0.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> print(dc.get_default_anchor_length(dim_id))

    Returns:
        Anchor length in mm; 0.0 if element_id is invalid or not a dimension.
    """

def get_distance(element_id: ElementId) -> point_3d:
    """Get the offset of the dimension line from the measured points.

    Returns the point on the dimension line that was given to
    `dimension_controller.create_dimension()` or `dimension_controller.set_distance()` (after
    projection onto the dimension plane for the latter). Returns a default point_3d (0, 0, 0) for
    invalid IDs and non-dimension elements, which is indistinguishable from a real point at the
    origin.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> line_point = dc.get_distance(dim_id)
        >>> print(line_point.x, line_point.y, line_point.z)

    Returns:
        Point on the dimension line, in model coordinates (mm); default point_3d (0, 0, 0) if
        element_id is invalid or not a dimension.
    """

def get_plane_normal(element_id: ElementId) -> point_3d:
    """Get the normal of the dimension plane.

    The normal may differ in sign from the one passed to `dimension_controller.create_dimension()`,
    because the plane is oriented towards the viewer on creation and by
    `dimension_controller.set_orientation()`. Returns a default point_3d (0, 0, 0) for invalid IDs
    and non-dimension elements.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> normal = dc.get_plane_normal(dim_id)
        >>> print(normal.x, normal.y, normal.z)

    Returns:
        point_3d normal of the dimension plane; default point_3d (0, 0, 0) if element_id is invalid
        or not a dimension.
    """

def get_plane_xl(element_id: ElementId) -> point_3d:
    """Get the direction of the dimension line (local X of the plane).

    This is the xl direction passed to `dimension_controller.create_dimension()`. Returns a default
    point_3d (0, 0, 0) for invalid IDs and non-dimension elements.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> xl = dc.get_plane_xl(dim_id)
        >>> print(xl.x, xl.y, xl.z)

    Returns:
        point_3d direction of the dimension line; default point_3d (0, 0, 0) if element_id is
        invalid or not a dimension.
    """

def get_segment_count(element_id: ElementId) -> int:
    """Get the number of segments of a dimension element.

    A segment is one stored measuring point together with its anchor and text position; use it as
    the upper bound for the segment_index of `dimension_controller.get_segment_distance()` and
    `dimension_controller.get_segment_direction()`. The count includes every stored point, so it can
    be larger than the length of `dimension_controller.get_dimension_points()`, which merges edge
    segments. Returns 0 for invalid IDs and non-dimension elements.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> for index in range(dc.get_segment_count(dim_id)):
        ...     print(index, dc.get_segment_distance(dim_id, index))

    Returns:
        Number of segments; 0 if element_id is invalid or not a dimension.
    """

def get_segment_distance(element_id: ElementId, segment_index: int) -> float:
    """Get the distance from the measured point to the dimension line for a segment.

    The distance is measured from the segment's measuring point to the dimension line along the
    plane's local Y direction and is signed, so it is negative for a point on the other side of the
    line. Valid indices are 0 to `dimension_controller.get_segment_count()` minus 1. Returns 0.0 for
    invalid IDs, non-dimension elements and indices at or above the segment count.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.
        segment_index: Zero-based segment index, in the range 0 to get_segment_count() - 1.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> if dc.get_segment_count(dim_id) > 0:
        ...     print(dc.get_segment_distance(dim_id, 0))

    Returns:
        Signed distance in mm; 0.0 if element_id is invalid, not a dimension, or segment_index is
        too large.
    """

def get_segment_direction(element_id: ElementId, segment_index: int) -> point_3d:
    """Get the unit direction from the measured point toward the dimension line for a segment.

    The vector points from the segment's measuring point to the matching point on the dimension line
    (the anchor direction) and has length 1. Valid indices are 0 to
    `dimension_controller.get_segment_count()` minus 1. Returns a default point_3d (0, 0, 0) for
    invalid IDs, non-dimension elements and indices at or above the segment count. Pair it with
    `dimension_controller.get_segment_distance()` to get the full offset vector.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.
        segment_index: Zero-based segment index, in the range 0 to get_segment_count() - 1.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> if dc.get_segment_count(dim_id) > 0:
        ...     direction = dc.get_segment_direction(dim_id, 0)
        ...     print(direction.x, direction.y, direction.z)

    Returns:
        Normalized point_3d; default point_3d (0, 0, 0) if element_id is invalid, not a dimension,
        or segment_index is too large.
    """

def get_total_dimension(element_id: ElementId) -> bool:
    """Check whether the overall (total) dimension is shown.

    Set the state with `dimension_controller.set_total_dimension()`. Returns False for invalid IDs
    and non-dimension elements, which is indistinguishable from a dimension that has the overall
    dimension hidden.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_total_dimension([dim_id], True)
        >>> print(dc.get_total_dimension(dim_id))

    Returns:
        True if the overall dimension is shown; False otherwise, including if element_id is invalid
        or not a dimension.
    """

def get_dimension_base_format(element_id: ElementId) -> dimension_base_format:
    """Get the base format (distance, sum or both) of a dimension element.

    The base format says whether the dimension texts show the single distances, the running sum, or
    both; sum_moved is the sum variant with moved text. There is no setter in this module. Returns
    dimension_base_format.none for invalid IDs, non-dimension elements and unknown formats.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> base_format = dc.get_dimension_base_format(dim_id)
        >>> if base_format == cadwork.dimension_base_format.none:
        ...     print('no dimension')

    Returns:
        A dimension_base_format value (distance_only, sum_only, distance_and_sum, sum_moved);
        dimension_base_format.none if element_id is invalid or not a dimension.
    """

def get_precision(element_id: ElementId) -> UnsignedInt:
    """Get the number of decimal places shown in the texts of a dimension element.

    Read-only counterpart of `dimension_controller.set_precision()`. Returns 0 for invalid IDs and
    non-dimension elements, which is indistinguishable from a dimension that shows whole numbers.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000.5, 0., 0.)],
        ... )
        >>> dc.set_precision([dim_id], 1)
        >>> print(dc.get_precision(dim_id))

    Returns:
        Number of decimal places; 0 if element_id is invalid or not a dimension.
    """

def get_text_size(element_id: ElementId) -> float:
    """Get the text size of a dimension element.

    Read-only counterpart of `dimension_controller.set_text_size()`. Returns 0.0 for invalid IDs and
    non-dimension elements.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_text_size([dim_id], 100.)
        >>> print(dc.get_text_size(dim_id))

    Returns:
        Text size, in mm; 0.0 if element_id is invalid or not a dimension.
    """

def get_line_thickness(element_id: ElementId) -> float:
    """Get the line thickness of a dimension element.

    Read-only counterpart of `dimension_controller.set_line_thickness()`. Returns 0.0 for invalid
    IDs and non-dimension elements, which is indistinguishable from a real thickness of 0.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_line_thickness([dim_id], 2.)
        >>> print(dc.get_line_thickness(dim_id))

    Returns:
        Line thickness; 0.0 if element_id is invalid or not a dimension.
    """

def get_text_color(element_id: ElementId) -> rgb_color:
    """Get the text color of a dimension element as an RGB value.

    Returns the color stored by `dimension_controller.set_text_color()` or the default color of a
    new dimension, as red, green and blue channels. This is the actual RGB value, not a cadwork
    color number. Returns black (0, 0, 0) for invalid IDs and non-dimension elements, which is
    indistinguishable from a real black text color.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_text_color([dim_id], 3)
        >>> color = dc.get_text_color(dim_id)
        >>> print(color.r, color.g, color.b)

    Returns:
        rgb_color with channels r, g and b in the range 0-255; (0, 0, 0) if element_id is invalid or
        not a dimension.
    """

def get_line_color(element_id: ElementId) -> rgb_color:
    """Get the line color of a dimension element as an RGB value.

    Returns the color stored by `dimension_controller.set_line_color()` or the default color of a
    new dimension, as red, green and blue channels. This is the actual RGB value, not a cadwork
    color number. Returns black (0, 0, 0) for invalid IDs and non-dimension elements, which is
    indistinguishable from a real black line color.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_line_color([dim_id], 5)
        >>> color = dc.get_line_color(dim_id)
        >>> print(color.r, color.g, color.b)

    Returns:
        rgb_color with channels r, g and b in the range 0-255; (0, 0, 0) if element_id is invalid or
        not a dimension.
    """

def is_distance_and_texts_shifted(element_id: ElementId) -> bool:
    """Check whether the distance and texts of a dimension element are marked as shifted.

    Reads the flag written by `dimension_controller.shift_distance_and_texts()`. Returns False for
    invalid IDs and non-dimension elements, which is indistinguishable from a dimension whose flag
    is cleared.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.shift_distance_and_texts([dim_id], True)
        >>> print(dc.is_distance_and_texts_shifted(dim_id))

    Returns:
        True if the texts are marked as shifted; False otherwise, including if element_id is invalid
        or not a dimension.
    """

def set_dimension_base_format(element_id_list: list[ElementId], format: dimension_base_format) -> None:
    """Set whether dimension texts show single distances, running sums, or both.

    Applies the format to every dimension in the list. IDs that are invalid or not dimension
    elements are skipped; an empty list does nothing. `dimension_base_format.none` is rejected: no
    element is changed and the call returns without raising an exception. The display is refreshed
    once at the end if automatic refresh is enabled. Read the value back with
    `dimension_controller.get_dimension_base_format()`.

    Parameters:
        element_id_list: List of dimension element IDs, e.g. returned by
            `dimension_controller.create_dimension()`.
        format: One of `dimension_base_format.distance_only`, `sum_only`, `distance_and_sum` or
            `sum_moved`. `dimension_base_format.none` is not a valid value to apply.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_dimension_base_format([dim_id], cadwork.dimension_base_format.distance_and_sum)
        >>> print(dc.get_dimension_base_format(dim_id))
    """

def set_unit(element_id_list: list[ElementId], unit: dimension_unit) -> None:
    """Set the unit in which dimension elements display their distances.

    Applies the unit to every dimension in the list, e.g. feet and inches for imperial drawings. IDs
    that are invalid or not dimension elements are skipped; an empty list does nothing.
    `dimension_unit.invalid` is rejected: no element is changed and no exception is raised. The
    display is refreshed once at the end if automatic refresh is enabled. Read the value back with
    `dimension_controller.get_unit()`.

    Parameters:
        element_id_list: List of dimension element IDs, e.g. returned by
            `dimension_controller.create_dimension()`.
        unit: One of `dimension_unit.millimeter`, `centimeter`, `meter`,
            `meter_centimeter_millimeter`, `feet_inch_fraction`, `feet_inch_decimal`,
            `inch_fraction`, `inch_decimal`, `decimal_feet` or `feet`. `dimension_unit.invalid` is
            not a valid value to apply.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_unit([dim_id], cadwork.dimension_unit.feet_inch_fraction)
        >>> print(dc.get_unit(dim_id))
    """

def get_unit(element_id: ElementId) -> dimension_unit:
    """Get the unit in which a dimension element displays its distances.

    Read-only counterpart of `dimension_controller.set_unit()`. Returns `dimension_unit.invalid` for
    invalid IDs and non-dimension elements, and also for an internal unit that has no public
    counterpart.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> unit = dc.get_unit(dim_id)
        >>> if unit == cadwork.dimension_unit.invalid:
        ...     print('not a dimension')

    Returns:
        A dimension_unit value, e.g. `dimension_unit.millimeter`; `dimension_unit.invalid` if
        element_id is invalid or not a dimension.
    """

def set_end_symbol(element_id_list: list[ElementId], symbol: dimension_end_symbol) -> None:
    """Set the symbol drawn at both ends of the dimension line.

    Applies the symbol to every dimension in the list. IDs that are invalid or not dimension
    elements are skipped; an empty list does nothing. `dimension_end_symbol.none` is valid and draws
    no symbol, while `dimension_end_symbol.invalid` is rejected: no element is changed and no
    exception is raised. The display is refreshed once at the end if automatic refresh is enabled.
    Read the value back with `dimension_controller.get_end_symbol()` and change its size with
    `dimension_controller.set_end_symbol_size()`.

    Parameters:
        element_id_list: List of dimension element IDs, e.g. returned by
            `dimension_controller.create_dimension()`.
        symbol: One of `dimension_end_symbol.none`, `arrow_open`, `arrow_hollow`, `arrow_filled`,
            `slash` or `circle`. `dimension_end_symbol.invalid` is not a valid value to apply.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_end_symbol([dim_id], cadwork.dimension_end_symbol.slash)
        >>> print(dc.get_end_symbol(dim_id))
    """

def get_end_symbol(element_id: ElementId) -> dimension_end_symbol:
    """Get the symbol drawn at both ends of the dimension line.

    Read-only counterpart of `dimension_controller.set_end_symbol()`. Returns
    `dimension_end_symbol.none` for a dimension that draws no symbol, and
    `dimension_end_symbol.invalid` for invalid IDs and non-dimension elements.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> symbol = dc.get_end_symbol(dim_id)
        >>> if symbol == cadwork.dimension_end_symbol.none:
        ...     print('no end symbol')

    Returns:
        A dimension_end_symbol value; `dimension_end_symbol.invalid` if element_id is invalid or not
        a dimension.
    """

def set_end_symbol_size(element_id_list: list[ElementId], size: float) -> None:
    """Set the size of the end symbol of dimension elements.

    Applies the size to every dimension in the list. IDs that are invalid or not dimension elements
    are skipped; an empty list does nothing. A negative size or NaN is rejected: no element is
    changed and no exception is raised. The display is refreshed once at the end if automatic
    refresh is enabled. Choose the symbol with `dimension_controller.set_end_symbol()` and read the
    size back with `dimension_controller.get_end_symbol_size()`.

    Parameters:
        element_id_list: List of dimension element IDs, e.g. returned by
            `dimension_controller.create_dimension()`.
        size: End-symbol size in mm. 0 is allowed; a negative value or NaN is rejected.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_end_symbol_size([dim_id], 50.)
        >>> print(dc.get_end_symbol_size(dim_id))
    """

def get_end_symbol_size(element_id: ElementId) -> float:
    """Get the size of the end symbol of a dimension element.

    Read-only counterpart of `dimension_controller.set_end_symbol_size()`. Returns 0.0 for invalid
    IDs and non-dimension elements, which is indistinguishable from a real size of 0.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> print(dc.get_end_symbol_size(dim_id))

    Returns:
        End-symbol size in mm; 0.0 if element_id is invalid or not a dimension.
    """

def set_text_font(element_id_list: list[ElementId], font: str) -> None:
    """Set the font of the texts of dimension elements.

    Applies the font family to every dimension in the list. IDs that are invalid or not dimension
    elements are skipped; an empty list does nothing. An empty font name is rejected: no element is
    changed and no exception is raised. The name is not checked against the installed fonts. The
    display is refreshed once at the end if automatic refresh is enabled. Read the value back with
    `dimension_controller.get_text_font()`.

    Parameters:
        element_id_list: List of dimension element IDs, e.g. returned by
            `dimension_controller.create_dimension()`.
        font: Font family name, e.g. 'Arial'. Must not be empty.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_text_font([dim_id], 'Arial')
        >>> print(dc.get_text_font(dim_id))
    """

def get_text_font(element_id: ElementId) -> str:
    """Get the font family of the texts of a dimension element.

    Read-only counterpart of `dimension_controller.set_text_font()`. Returns an empty string for
    invalid IDs and non-dimension elements.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> print(dc.get_text_font(dim_id))

    Returns:
        Font family name; empty string if element_id is invalid or not a dimension.
    """

def set_dimension_line_type(element_id_list: list[ElementId], type: dimension_line_type) -> None:
    """Set whether the dimension line of dimension elements is drawn solid or dashed.

    Applies the line type to every dimension in the list. IDs that are invalid or not dimension
    elements are skipped; an empty list does nothing. The dimension line is always drawn, so
    `dimension_line_type.none` and `dimension_line_type.invalid` are rejected: no element is changed
    and no exception is raised. The display is refreshed once at the end if automatic refresh is
    enabled. Read the value back with `dimension_controller.get_dimension_line_type()`; the anchor
    and trace lines have their own setters.

    Parameters:
        element_id_list: List of dimension element IDs, e.g. returned by
            `dimension_controller.create_dimension()`.
        type: `dimension_line_type.solid` or `dimension_line_type.dashed`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_dimension_line_type([dim_id], cadwork.dimension_line_type.dashed)
        >>> print(dc.get_dimension_line_type(dim_id))
    """

def get_dimension_line_type(element_id: ElementId) -> dimension_line_type:
    """Get how the dimension line of a dimension element is drawn.

    Read-only counterpart of `dimension_controller.set_dimension_line_type()`. A dimension line that
    is not marked dashed reads back as solid. Returns `dimension_line_type.invalid` for invalid IDs
    and non-dimension elements.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> if dc.get_dimension_line_type(dim_id) == cadwork.dimension_line_type.dashed:
        ...     print('dashed')

    Returns:
        `dimension_line_type.solid` or `dimension_line_type.dashed`; `dimension_line_type.invalid`
        if element_id is invalid or not a dimension.
    """

def set_anchor_line_type(element_id_list: list[ElementId], type: dimension_line_type) -> None:
    """Set whether the anchor lines of dimension elements are drawn solid, dashed or not at all.

    Anchor lines are the extension lines between the measuring points and the dimension line. IDs
    that are invalid or not dimension elements are skipped; an empty list does nothing.
    `dimension_line_type.invalid` is rejected: no element is changed and no exception is raised. The
    display is refreshed once at the end if automatic refresh is enabled. Read the value back with
    `dimension_controller.get_anchor_line_type()`.

    Parameters:
        element_id_list: List of dimension element IDs, e.g. returned by
            `dimension_controller.create_dimension()`.
        type: `dimension_line_type.none` hides the anchor lines; `solid` or `dashed` draws them.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_anchor_line_type([dim_id], cadwork.dimension_line_type.none)
        >>> print(dc.get_anchor_line_type(dim_id))
    """

def get_anchor_line_type(element_id: ElementId) -> dimension_line_type:
    """Get how the anchor lines of a dimension element are drawn.

    Read-only counterpart of `dimension_controller.set_anchor_line_type()`. Returns
    `dimension_line_type.invalid` for invalid IDs and non-dimension elements.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> if dc.get_anchor_line_type(dim_id) == cadwork.dimension_line_type.none:
        ...     print('anchor lines hidden')

    Returns:
        `dimension_line_type.none` (hidden), `solid` or `dashed`; `dimension_line_type.invalid` if
        element_id is invalid or not a dimension.
    """

def set_trace_line_type(element_id_list: list[ElementId], type: dimension_line_type) -> None:
    """Set whether the trace lines of dimension elements are drawn solid, dashed or not at all.

    IDs that are invalid or not dimension elements are skipped; an empty list does nothing.
    `dimension_line_type.invalid` is rejected: no element is changed and no exception is raised. The
    display is refreshed once at the end if automatic refresh is enabled. Read the value back with
    `dimension_controller.get_trace_line_type()`.

    Parameters:
        element_id_list: List of dimension element IDs, e.g. returned by
            `dimension_controller.create_dimension()`.
        type: `dimension_line_type.none` hides the trace lines; `solid` or `dashed` draws them.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_trace_line_type([dim_id], cadwork.dimension_line_type.solid)
        >>> print(dc.get_trace_line_type(dim_id))
    """

def get_trace_line_type(element_id: ElementId) -> dimension_line_type:
    """Get how the trace lines of a dimension element are drawn.

    Read-only counterpart of `dimension_controller.set_trace_line_type()`. Returns
    `dimension_line_type.invalid` for invalid IDs and non-dimension elements.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> print(dc.get_trace_line_type(dim_id))

    Returns:
        `dimension_line_type.none` (hidden), `solid` or `dashed`; `dimension_line_type.invalid` if
        element_id is invalid or not a dimension.
    """

def set_anchor_distance_from_reference_point(element_id_list: list[ElementId], from_reference_point: bool) -> None:
    """Set whether the anchors of dimension elements measure their distance from the reference
    point.

    The anchors are recomputed immediately, so the new reference takes effect at once. IDs that are
    invalid or not dimension elements are skipped; an empty list does nothing. The display is
    refreshed once at the end if automatic refresh is enabled. Read the state back with
    `dimension_controller.is_anchor_distance_from_reference_point()`.

    Parameters:
        element_id_list: List of dimension element IDs, e.g. returned by
            `dimension_controller.create_dimension()`.
        from_reference_point: True to measure the anchor distance from the reference point, False
            otherwise.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> dc.set_anchor_distance_from_reference_point([dim_id], True)
        >>> print(dc.is_anchor_distance_from_reference_point(dim_id))
    """

def is_anchor_distance_from_reference_point(element_id: ElementId) -> bool:
    """Check whether the anchors of a dimension element measure their distance from the reference
    point.

    Read-only counterpart of `dimension_controller.set_anchor_distance_from_reference_point()`.
    Returns False for invalid IDs and non-dimension elements, which is indistinguishable from a
    dimension that has the option off.

    Parameters:
        element_id: Element ID of a dimension, e.g. returned by
            `dimension_controller.create_dimension()`.

    Examples:
        >>> import cadwork
        >>> import dimension_controller as dc

        >>> dim_id = dc.create_dimension(
        ...     cadwork.point_3d(1., 0., 0.),
        ...     cadwork.point_3d(0., 0., 1.),
        ...     cadwork.point_3d(0., 0., 500.),
        ...     [cadwork.point_3d(0., 0., 0.), cadwork.point_3d(2000., 0., 0.)],
        ... )
        >>> print(dc.is_anchor_distance_from_reference_point(dim_id))

    Returns:
        True if the anchor distance is measured from the reference point; False otherwise, including
        if element_id is invalid or not a dimension.
    """
