"""Core data model of the cadwork API.

Defines the foundational types, enums, and value objects shared across
all controller modules: geometric primitives, identifier types (elements,
materials, end-types, multi-layer sets, etc.), classification enums
(element types, IFC types, machine and BTL versions, multi-layer kinds,
display options), and the configurable option/property objects passed
into controllers. This module describes *what things are* in cadwork;
the controller modules describe *what you can do with them*.
"""

# --- Type aliases ---
from .api_types import AxisId as AxisId
from .api_types import ColorId as ColorId
from .api_types import ElementId as ElementId
from .api_types import EndtypeId as EndtypeId
from .api_types import MaterialId as MaterialId
from .api_types import MenuIndex as MenuIndex
from .api_types import MultiLayerSetId as MultiLayerSetId
from .api_types import ReferenceSide as ReferenceSide
from .api_types import UnsignedInt as UnsignedInt
from .api_types import UserAttributeId as UserAttributeId

# --- Data classes ---
from .active_point_result import active_point_result as active_point_result
from .attribute_display_settings import attribute_display_settings as attribute_display_settings
from .bim_team_upload_result import bim_team_upload_result as bim_team_upload_result
from .camera_data import camera_data as camera_data
from .connector_axis_item import connector_axis_item as connector_axis_item
from .coordinate_system_data import coordinate_system_data as coordinate_system_data
from .double_shoulder_options import double_shoulder_options as double_shoulder_options
from .edge_list import edge_list as edge_list
from .element_filter import element_filter as element_filter
from .element_level_of_detail_options import element_level_of_detail_options as element_level_of_detail_options
from .element_map_query import element_map_query as element_map_query
from .element_module_detail import element_module_detail as element_module_detail
from .element_module_properties import element_module_properties as element_module_properties
from .element_segment import element_segment as element_segment
from .export_solid_cut import export_solid_cut as export_solid_cut
from .extended_settings import extended_settings as extended_settings
from .facet_list import facet_list as facet_list
from .file_export_options import file_export_options as file_export_options
from .heel_shoulder_beam_geometry import heel_shoulder_beam_geometry as heel_shoulder_beam_geometry
from .heel_shoulder_options import heel_shoulder_options as heel_shoulder_options
from .hit_result import hit_result as hit_result
from .ifc_material_definition import ifc_material_definition as ifc_material_definition
from .ifc_options import ifc_options as ifc_options
from .ifc_options_aggregation import ifc_options_aggregation as ifc_options_aggregation
from .ifc_options_level_of_detail import ifc_options_level_of_detail as ifc_options_level_of_detail
from .ifc_options_project_data import ifc_options_project_data as ifc_options_project_data
from .ifc_options_properties import ifc_options_properties as ifc_options_properties
from .iges_export_options import iges_export_options as iges_export_options
from .import_3dc_options import import_3dc_options as import_3dc_options
from .layer_settings import layer_settings as layer_settings
from .panel_prefab_element_data import panel_prefab_element_data as panel_prefab_element_data
from .panel_prefab_element_settings import panel_prefab_element_settings as panel_prefab_element_settings
from .point import point as point
from .point_2d import point_2d as point_2d
from .point_3d import point_3d as point_3d
from .polygon_list import polygon_list as polygon_list
from .prefab_layer_info import prefab_layer_info as prefab_layer_info
from .rhino_options import rhino_options as rhino_options
from .rgb_color import rgb_color as rgb_color
from .sat_export_options import sat_export_options as sat_export_options
from .shoulder_beam_geometry import shoulder_beam_geometry as shoulder_beam_geometry
from .shoulder_options import shoulder_options as shoulder_options
from .step_export_options import step_export_options as step_export_options
from .text_object_options import text_object_options as text_object_options
from .vertex_list import vertex_list as vertex_list
from .wall_section import wall_section as wall_section
from .window_geometry import window_geometry as window_geometry

# --- Enumerations ---
from .background_type import background_type as background_type
from .bim_team_upload_result_code import bim_team_upload_result_code as bim_team_upload_result_code
from .btl_version import btl_version as btl_version
from .dimension_base_format import dimension_base_format as dimension_base_format
from .dimension_end_symbol import dimension_end_symbol as dimension_end_symbol
from .dimension_line_type import dimension_line_type as dimension_line_type
from .dimension_unit import dimension_unit as dimension_unit
from .display_attribute import display_attribute as display_attribute
from .division_zone_direction import division_zone_direction as division_zone_direction
from .dxf_export_version import dxf_export_version as dxf_export_version
from .dxf_layer_format_type import dxf_layer_format_type as dxf_layer_format_type
from .element_grouping_type import element_grouping_type as element_grouping_type
from .element_segment_type import element_segment_type as element_segment_type
from .element_type import element_type as element_type
from .end_type import end_type as end_type
from .file_export_format import file_export_format as file_export_format
from .event_type import event_type as event_type
from .hundegger_machine_type import hundegger_machine_type as hundegger_machine_type
from .ifc_2x3_element_type import ifc_2x3_element_type as ifc_2x3_element_type
from .ifc_element_combine_behaviour import ifc_element_combine_behaviour as ifc_element_combine_behaviour
from .ifc_predefined_type import ifc_predefined_type as ifc_predefined_type
from .language import language as language
from .multi_layer_cover_type import multi_layer_cover_type as multi_layer_cover_type
from .multi_layer_subtype import multi_layer_subtype as multi_layer_subtype
from .multi_layer_type import multi_layer_type as multi_layer_type
from .navigation_widget_subwindow_position import (
    navigation_widget_subwindow_position as navigation_widget_subwindow_position,
)
from .node_symbol import node_symbol as node_symbol
from .panel_prefab_element_type import panel_prefab_element_type as panel_prefab_element_type
from .prefab_layer_side import prefab_layer_side as prefab_layer_side
from .process_type import process_type as process_type
from .projection_type import projection_type as projection_type
from .render_view_type import render_view_type as render_view_type
from .shortcut_key import shortcut_key as shortcut_key
from .shortcut_key_modifier import shortcut_key_modifier as shortcut_key_modifier
from .shoulder_drilling_orientation import shoulder_drilling_orientation as shoulder_drilling_orientation
from .spline_surface_order import spline_surface_order as spline_surface_order
from .standard_element_type import standard_element_type as standard_element_type
from .text_element_type import text_element_type as text_element_type
from .vba_catalog_item_type import vba_catalog_item_type as vba_catalog_item_type
from .wall_section_type import wall_section_type as wall_section_type
from .weinmann_mfb_version import weinmann_mfb_version as weinmann_mfb_version
from .working_plane_exit_view import working_plane_exit_view as working_plane_exit_view

__all__ = [
    # Type aliases
    'AxisId',
    'ColorId',
    'ElementId',
    'EndtypeId',
    'MaterialId',
    'MenuIndex',
    'MultiLayerSetId',
    'ReferenceSide',
    'UnsignedInt',
    'UserAttributeId',
    # Data classes
    'export_solid_cut',
    'wall_section',
    'element_segment',
    'prefab_layer_info',
    'element_level_of_detail_options',
    'file_export_options',
    'iges_export_options',
    'sat_export_options',
    'step_export_options',
    'active_point_result',
    'attribute_display_settings',
    'bim_team_upload_result',
    'camera_data',
    'connector_axis_item',
    'coordinate_system_data',
    'double_shoulder_options',
    'edge_list',
    'element_filter',
    'element_map_query',
    'element_module_detail',
    'element_module_properties',
    'extended_settings',
    'facet_list',
    'heel_shoulder_beam_geometry',
    'heel_shoulder_options',
    'hit_result',
    'ifc_material_definition',
    'ifc_options',
    'ifc_options_aggregation',
    'ifc_options_level_of_detail',
    'ifc_options_project_data',
    'ifc_options_properties',
    'import_3dc_options',
    'layer_settings',
    'panel_prefab_element_data',
    'panel_prefab_element_settings',
    'point',
    'point_2d',
    'point_3d',
    'polygon_list',
    'rhino_options',
    'rgb_color',
    'shoulder_beam_geometry',
    'shoulder_options',
    'text_object_options',
    'vertex_list',
    'window_geometry',
    # Enumerations
    "dimension_end_symbol",
    "dimension_line_type",
    "dimension_unit",
    'background_type',
    'spline_surface_order',
    'wall_section_type',
    'element_segment_type',
    'event_type',
    'navigation_widget_subwindow_position',
    'prefab_layer_side',
    'bim_team_upload_result_code',
    'btl_version',
    'dimension_base_format',
    'display_attribute',
    'division_zone_direction',
    'dxf_export_version',
    'dxf_layer_format_type',
    'file_export_format',
    'element_grouping_type',
    'element_type',
    'end_type',
    'hundegger_machine_type',
    'ifc_2x3_element_type',
    'ifc_element_combine_behaviour',
    'ifc_predefined_type',
    'language',
    'multi_layer_cover_type',
    'multi_layer_subtype',
    'multi_layer_type',
    'node_symbol',
    'panel_prefab_element_type',
    'render_view_type',
    'process_type',
    'projection_type',
    'shortcut_key',
    'shortcut_key_modifier',
    'shoulder_drilling_orientation',
    'standard_element_type',
    'text_element_type',
    'vba_catalog_item_type',
    'weinmann_mfb_version',
    'working_plane_exit_view',
    # Module-level functions
    'get_auto_attribute_elements',
    'set_auto_attribute',
]

def get_auto_attribute_elements() -> list[int]:
    """Get the element IDs an auto attribute script has to compute a value for.

    Only meaningful inside an auto attribute script, i.e. a script that cadwork runs to calculate
    the value of an auto-filled user attribute. The list contains the elements of the types selected
    for that attribute in the attribute manager dialog; the script should compute one value per
    element and pass them to `cadwork.set_auto_attribute()`. Elements that never receive a value
    through `cadwork.set_auto_attribute()` end up with an empty attribute value. The list is not
    cleared when a run ends, so outside a run it is empty or still holds the elements of the
    previous run.

    Examples:
        >>> import cadwork
        >>> import attribute_controller as ac

        >>> for element_id in cadwork.get_auto_attribute_elements():
        ...     name = ac.get_name(element_id)
        ...     cadwork.set_auto_attribute([element_id], name.upper())

    Returns:
        List of element IDs to calculate the attribute for. Outside an auto attribute run, an empty
        list or the elements of the previous run.
    """

def set_auto_attribute(elements: list[int], value: str) -> None:
    """Set the auto attribute value of elements from within an auto attribute script.

    Only meaningful inside an auto attribute script. Stores the given text as the result for each
    listed element; when the script finishes successfully, cadwork writes the stored text into the
    auto-filled attribute of the elements from `cadwork.get_auto_attribute_elements()`. Values for
    other element IDs are ignored, and nothing is written if the script fails. Calling it again for
    the same element replaces the earlier value; elements that never get a value receive an empty
    string. Outside an auto attribute run the value is not written to any element.

    Parameters:
        elements: List of element IDs that receive the value, normally taken from
            `cadwork.get_auto_attribute_elements()`.
        value: Attribute value as text. Numbers must be converted with `str()` or formatted by the
            script.

    Examples:
        >>> import cadwork
        >>> import geometry_controller as gc

        >>> for element_id in cadwork.get_auto_attribute_elements():
        ...     length = gc.get_length(element_id)
        ...     cadwork.set_auto_attribute([element_id], f'{length:.0f}')
    """
