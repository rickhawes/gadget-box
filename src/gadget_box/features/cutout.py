"""A plate cutout feature."""

from dataclasses import dataclass

from gadget_box.core import (
    Assembler,
    CircleFigure,
    ExtrudedBlock,
    FeatureDesiredSize,
    Figure,
    Mm,
    RectangleFigure,
    SlotFigure,
    TubeBlock,
    Vec2,
)

from .rib import Rib


@dataclass(frozen=True)
class CutoutStyle:
    """Stylize the cutout."""

    rib: Rib | None = None
    """Rib to use"""


class Cutout:
    """
    A cutout of a plate. It can also be outlined with a rib.
    """

    shape: Figure
    """Figure to use"""
    style: CutoutStyle
    """Style for the extra stuff around the cutout"""

    NO_RIB = CutoutStyle(rib=None)
    """Cutout style with no rib"""

    WITH_RIB = CutoutStyle(rib=Rib.STD)
    """Cutout style with a standard sized rib."""

    def __init__(self, shape: Figure, style: CutoutStyle = CutoutStyle()) -> None:
        """
        Args:
            shape (Figure): The 2D shape to cut out.
            rib (Rib | None): The rib to outline the cutout with.
        """
        self.shape = shape
        self.style = style

    def desired_size(self) -> FeatureDesiredSize:
        """Desired cutout size."""
        cutout_size = self.shape.size
        if self.style.rib is not None:
            rw = self.style.rib.width
            cutout_size = cutout_size + 2 * Vec2(rw, rw)
        return FeatureDesiredSize(cutout_size, False)

    def render(self, asm: Assembler) -> None:
        """Render the feature on the assembler."""
        # the same rendering formula is used for all types of cutouts
        cutout_asm = asm.make_cutout_sub()
        cutout_asm.place_block(ExtrudedBlock(self.shape, asm.plate_depth))

        if self.style.rib is not None:
            rib = TubeBlock(self.shape, self.style.rib.width, self.style.rib.depth)
            asm.place_block(rib)

        # if self.style.outside_holes is not None:
        #     hp = self.style.outside_holes
        #     hole = CylinderBlock(hp.radius, asm.plate_depth)
        #     if hp.axis == Ax2.X:
        #         places = [
        #             Assembler.Place(offset=Vec2(-hp.distance / 2, 0)),
        #             Assembler.Place(offset=Vec2(hp.distance / 2, 0)),
        #         ]
        #     else:
        #         places = [
        #             Assembler.Place(offset=Vec2(0, -hp.distance / 2)),
        #             Assembler.Place(offset=Vec2(0, hp.distance / 2)),
        #         ]
        #     asm.place_block(hole, places)


class CircleCutout(Cutout):
    """
    A circle cutout of a plate. It can also be outlined with a rib.
    """

    def __init__(self, radius: Mm, style: CutoutStyle = CutoutStyle()) -> None:
        """
        Args:
            radius: The radius of the circle
            style: The extras to go along the with the cutout.
        """
        super().__init__(CircleFigure(radius), style)


class RectangleCutout(Cutout):
    """
    A recangle cutout of a plate. It can also be outlined with a rib.
    """

    def __init__(
        self, width: Mm, height: Mm, rounding=0, style: CutoutStyle = CutoutStyle()
    ) -> None:
        """
        Args:
            width: The width of the rectangle
            height: The height of the rectangle
            style: The extras to go along the with the cutout.
        """
        super().__init__(RectangleFigure(width, height, rounding), style)


class SlotCutout(Cutout):
    """
    A slot cutout with cicular ends (x-dir).
    """

    def __init__(
        self, width: Mm, height: Mm, style: CutoutStyle = CutoutStyle()
    ) -> None:
        """
        Args:
            width: The width of the slot
            height: The height of the slot
            style: The extras to go along the with the cutout.
        """
        super().__init__(SlotFigure(width, height), style)
