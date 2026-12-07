"""Holes that go through the plate."""

from dataclasses import dataclass, replace
from typing import Sequence

from gadget_box.core import (
    Assembler,
    CylinderBlock,
    Feature,
    FeatureDesiredSize,
    Mm,
    Vec2,
)


@dataclass(frozen=True)
class AdornHoles:
    """Adorn with holes around a interior feature.

    Attr:
        feature: The interior feature to adorn holes around.
        outset: The distance from the feature's edge to place the hole's center.
        diameter: The diameter of the holes.
        pattern: The pattern of holes to place.
    """

    feature: Feature | None
    """Interior feature"""
    outset: Vec2
    """The dx and dy to outset the hole center. New size 
       is feature.size + 2 (dx, dy)."""
    diameter: Mm
    """The hole diameter."""
    pattern: Sequence[Vec2]
    """The hole pattern, normalized [-1, 1] to the adorned size"""

    TWO_HORZ_HOLES = [Vec2(-1, 0), Vec2(1, 0)]
    """Two holes on the X-axis."""
    TWO_VERT_HOLES = [Vec2(0, -1), Vec2(0, 1)]
    """Two holes on the Y-axis."""
    CORNER_HOLES = [Vec2(-1, -1), Vec2(-1, 1), Vec2(1, 1), Vec2(1, -1)]
    """Four holes in each corner."""

    def desired_size(self) -> FeatureDesiredSize:
        """Desired size includes size of the pattern the hole diameter."""
        size = 2 * self.outset + Vec2(self.diameter, self.diameter)
        if self.feature is not None:
            desired_size = self.feature.desired_size()
            return replace(desired_size, min_size=size + desired_size.min_size)
        return FeatureDesiredSize(min_size=size)

    def render(self, asm: Assembler) -> None:
        """Render the holes in the assembler."""
        if self.feature is not None:
            self.feature.render(asm)
        norm_size = self.desired_size().min_size / 2
        hole = CylinderBlock(self.diameter / 2, asm.plate_depth)
        pattern = [Vec2(l.x * norm_size.x, l.y * norm_size.y) for l in self.pattern]
        places = [Assembler.Place(offset=l) for l in pattern]
        asm.place_block(hole, places, cut=True)
