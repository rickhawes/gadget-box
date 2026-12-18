"""A model that has is a basic plate."""

from dataclasses import dataclass

from gadget_box.core import (
    Assembler,
    BoxBlock,
    ExtrudedBlock,
    FeaturePlate,
    Figure,
    GridLayout,
    Mm,
    Rendering,
    Vec2,
)


@dataclass(frozen=True)
class PlateStyle:
    """The style for a plate model"""

    thickness: Mm = 4.0
    """The thickness of the plate. """
    radius: Mm = 2.0
    """The corner radius of the plate."""
    feature_inset: Mm = 0
    """The inset for features"""


def render_basic_plate(
    size: Vec2, features: FeaturePlate | None = None, style: PlateStyle = PlateStyle()
) -> Rendering:
    """Render a rectangulare plate model with features.

    Args:
        size: The size of the plate.
        features: The features to render on the plate.
        style: The style of the plate including the thickness.

    """
    base_block = BoxBlock(size.x, size.y, style.thickness, style.radius)
    plate_asm = Assembler.make_with_block(base_block)
    if features is not None:
        rc = plate_asm.plate_rc.resize(Vec2(-style.feature_inset, -style.feature_inset))
        features.render_features(plate_asm, GridLayout(), rc)
    return plate_asm.render()


def render_figure_plate(
    figure: Figure,
    features: FeaturePlate | None = None,
    style: PlateStyle = PlateStyle(),
) -> Rendering:
    """Render a plate based on a general figure.

    Args:
        figure: The figure to extrude to form the plate.
        features: The features to render on the plate.
        style: The style of the plate including the thickness.
    """
    base_block = ExtrudedBlock(figure, style.thickness)
    plate_asm = Assembler.make_with_block(base_block)
    if features is not None:
        rc = plate_asm.plate_rc.resize(Vec2(-style.feature_inset, -style.feature_inset))
        features.render_features(plate_asm, GridLayout(), rc)
    return plate_asm.render()
