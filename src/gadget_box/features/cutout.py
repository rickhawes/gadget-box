"""A plate cutout feature."""

from gadget_box.core import (
    Assembler,
    CircleFigure,
    ExtrudedBlock,
    FeatureDesiredSize,
    Figure,
    Mm,
    Rib,
    TubeBlock,
    Vec2,
)


class Cutout:
    """
    A cutout of a plate. It can also be outlined with a rib.
    """

    shape: Figure
    """Figure to use"""
    rib: Rib | None
    """Rib to use"""

    def __init__(self, shape: Figure, rib: Rib | None = None) -> None:
        """
        Args:
            shape (Figure): The 2D shape to cut out.
            rib (Rib | None): The rib to outline the cutout with.
        """
        self.shape = shape
        self.rib = rib

    def desired_size(self) -> FeatureDesiredSize:
        """Desired cutout size."""
        rib = 2 * self.rib.width if self.rib is not None else 0
        size = self.shape.size + Vec2(rib, rib)
        return FeatureDesiredSize(size, False)

    def render(self, asm: Assembler) -> None:
        """Render the feature on the assembler."""
        # the same rendering formula is used for all types of cutouts
        cutout_asm = asm.make_cutout_sub()
        cutout_asm.place_block(ExtrudedBlock(self.shape, asm.plate_depth))

        if self.rib is not None:
            rib = TubeBlock(self.shape, self.rib.width, self.rib.depth)
            asm.place_block(rib)


class CircleCutout(Cutout):
    """
    A circle cutout of a plate. It can also be outlined with a rib.
    """

    def __init__(self, radius: Mm, rib: Rib | None = None) -> None:
        """
        Args:
            radius: The radius of the circle
            rib (Rib | None): The rib to outline the cutout with.
        """
        super().__init__(CircleFigure(radius), rib)
