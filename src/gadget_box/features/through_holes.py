"""Holes that go through the plate."""

from enum import Enum
from typing import Sequence

from gadget_box.core import Assembler, CylinderBlock, FeatureDesiredSize, Mm, Vec2


class StandardScrewDiameters(float, Enum):
    """Standard screw hole diameters"""

    M2 = 2.1
    M3 = 3.1
    M4 = 4.1
    M5 = 5.1
    M6 = 6.1


class MultipleHoles:
    """Multple through holes"""

    _pattern: list[Vec2]
    """The locations of the holes relative to the center"""
    _pattern_size: Vec2
    """The size of the pattern."""
    hole_diameter: Mm
    """The hole diameter."""

    def __init__(self, locations: Sequence[Vec2], hole_diameter: Mm) -> None:
        # compute the min and max of the locations to center the holes
        bound = Vec2.to_bound(locations)
        self._pattern_size = bound.size
        self._pattern = [l - bound.center for l in locations]
        self.hole_diameter = hole_diameter

    def desired_size(self) -> FeatureDesiredSize:
        """Desired size includes size of the pattern the hole diameter."""
        size = self._pattern_size + Vec2(self.hole_diameter, self.hole_diameter)
        return FeatureDesiredSize(min_size=size)

    def render(self, asm: Assembler) -> None:
        """Render the holes in the assembler."""
        hole = CylinderBlock(self.hole_diameter / 2, asm.plate_depth)
        places = [Assembler.Place(offset=l) for l in self._pattern]
        asm.place_block(hole, places, cut=True)


class FourHoles(MultipleHoles):
    """4 holes at the corners of a rectangle."""

    def __init__(self, width: Mm, height: Mm, hole_diameter: Mm) -> None:
        """
        Args:
            width: The width of the rectangle.
            height: The height of the rectangle.
            hole_diameter: The diameter of the holes.
        """
        dx, dy = width / 2, height / 2
        pattern = [Vec2(-dx, -dy), Vec2(-dx, dy), Vec2(dx, -dy), Vec2(dx, dy)]
        super().__init__(pattern, hole_diameter)
