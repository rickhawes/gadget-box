"""A feature to place a space in a feature layout."""

from dataclasses import dataclass

from gadget_box.core import (
    Assembler,
    Feature,
    FeatureDesiredSize,
    FillPattern,
    HolePatternBlock,
    Mm,
    Vec2,
)


@dataclass
class Spacer:
    """A spacer feature fills space to help with the layout of a plate.

    A spacer can have specific minimum size through the `height`
    and `width` and be made expandable through`more_x` and
    `more_y` parameters. A spacer can have a hole pattern or
    be solid.

    """

    width: Mm = 0
    height: Mm = 0
    more_x: bool = False
    more_y: bool = False
    fill: FillPattern | None = None

    def desired_size(self) -> FeatureDesiredSize:
        """Return the desired size of the spacer."""
        return FeatureDesiredSize(
            Vec2(self.width, self.height), self.more_x, self.more_y
        )

    def render(self, asm: Assembler) -> None:
        """Render the spacer to the `asm`."""
        if self.fill is not None:
            size = asm.plate_bx.size
            block = HolePatternBlock(size.x, size.y, size.z, self.fill)
            asm.place_block(block, cut=True)


class XSpacer(Spacer):
    """A spacer that expands horizontally."""

    def __init__(self, width: Mm = 0):
        super().__init__(width=width, more_x=(width == 0))

class YSpacer(Spacer):
    """A spacer that expands vertically."""

    def __init__(self, height: Mm = 0, more_y=True):
        super().__init__(height, more_y=(height == 0))


@dataclass
class EqualSpacer:
    """A spacer that matches the enclosed features desired size."""

    feature: Feature

    def desired_size(self) -> FeatureDesiredSize:
        """Return the desired size of the spacer."""
        return self.feature.desired_size()

    def render(self, asm: Assembler) -> None:
        """Render the spacer to the `asm`."""
