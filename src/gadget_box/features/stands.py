"""Stands are placed on the plate to hold boards and other things."""

from dataclasses import dataclass
from typing import Sequence

from gadget_box.core import Assembler, CylinderBlock, FeatureDesiredSize, Mm, Vec2

from .fasteners import ScrewInsertBlock


@dataclass(frozen=True)
class StandStyle:
    """Style for a stand"""

    insert: CylinderBlock
    """The screw insert for the stand."""
    rise: Mm = 1.5
    """The amount to add to height of the stand beyond the inset."""
    radius_ratio: Mm = 1.9
    """The ratio of the insert bore hole to the stand ratio."""


class PlacedStands:
    """A feature Multple stands and specific points."""

    _pattern: list[Vec2]
    """The locations of the stand relative to the center"""
    _pattern_size: Vec2
    """The size of the pattern of stands."""
    style: StandStyle

    def __init__(
        self,
        locations: Sequence[Vec2],
        style: StandStyle = StandStyle(ScrewInsertBlock.M3X5_7),
    ) -> None:
        # compute the min and max of the locations to center the holes
        bound = Vec2.to_bound(locations)
        self._pattern_size = bound.size
        self._pattern = [l - bound.center for l in locations]
        self.style = style

    def desired_size(self) -> FeatureDesiredSize:
        """Desired size includes size of the pattern the hole diameter."""
        stand_diameter = 2 * self.style.insert.radius * self.style.radius_ratio
        size = self._pattern_size + Vec2(stand_diameter, stand_diameter)
        return FeatureDesiredSize(min_size=size)

    def render(self, asm: Assembler) -> None:
        """Render the holes in the assembler."""
        stand_r = self.style.insert.radius * self.style.radius_ratio
        stand_height = self.style.insert.height + self.style.rise
        stand_places = [Assembler.Place(offset=l) for l in self._pattern]
        stand = CylinderBlock(stand_r, stand_height)
        asm.place_block(stand, stand_places)
        bx = asm.place_bx(asm.plate_rc.to_bx(dz=stand_height).size)
        insert_asm = asm.make_sub(bx, cutout_mode=True)
        insert_asm.place_block(self.style.insert, stand_places)


class FourStands(PlacedStands):
    """A feature with 4 stands at the corners of a rectangle."""

    def __init__(
        self,
        width: Mm,
        height: Mm,
        style: StandStyle = StandStyle(ScrewInsertBlock.M3X5_7),
    ) -> None:
        """
        Args:
            width: The width of the rectangle.
            height: The height of the rectangle.
            style: The style of the stand
        """
        dx, dy = width / 2, height / 2
        pattern = [Vec2(-dx, -dy), Vec2(-dx, dy), Vec2(dx, -dy), Vec2(dx, dy)]
        super().__init__(pattern, style)
