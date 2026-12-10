"""A model that has is a basic plate."""

from dataclasses import dataclass

from gadget_box.core import Assembler, BoxBlock, FeaturePlate, Mm, Rendering, Vec2
from gadget_box.core.layouts import GridLayout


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
    size: Vec2, feature: FeaturePlate | None = None, style: PlateStyle = PlateStyle()
) -> Rendering:
    """Render a basic plate model with features."""
    base_block = BoxBlock(size.x, size.y, style.thickness, style.radius)
    plate_asm = Assembler.make_with_block(base_block)
    if feature is not None:
        rc = plate_asm.plate_rc.resize(Vec2(-style.feature_inset, -style.feature_inset))
        feature.render_features(plate_asm, GridLayout(), rc)
    return plate_asm.render()
