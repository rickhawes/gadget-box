"""Classes for rendering for common fasterner."""

from dataclasses import dataclass
from enum import Enum
from typing import Protocol

from gadget_box.core import Assembler, AxDir3, CounterSinkBlock, CylinderBlock, Mm, Vec3
from gadget_box.features import ScrewCountersinkBlock, ScrewInsertBlock


class LidFastener(Protocol):
    """Protocol that defines a pair of fasteners for a base and lid."""

    @property
    def layout_radius(self) -> Mm:
        """Amount of space that this fastener will take in layout.

        Layout space include space for holes and for needed walls around the holes.
        Should be considered a minimum.
        """

    def render_lid(self, asm: Assembler, places: Assembler.Places) -> None:
        """Render the lid hole.

        Lids are assembled to be printed, which has the top of the lid as the bottom
        of the print. The assembler's plate is the lid.
        """

    def render_base(self, asm: Assembler, places: Assembler.Places) -> None:
        """Render the base hole.

        Base are assembled to be printed, which means that assembler's plate is

        """


class NoLidFastener:
    """No lid"""

    @property
    def layout_radius(self) -> Mm:
        """the layout size"""
        return 0

    def render_lid(self, asm: Assembler, places: Assembler.Places) -> None:
        """Render the lid in passed in places."""

    def render_base(self, asm: Assembler, places: Assembler.Places) -> None:
        """Render the base in passed in places."""


@dataclass(frozen=True)
class ScrewLidFastner:
    """The lid has a countersunk flat screw and bottom has screw insert"""

    lid: CounterSinkBlock
    base: CylinderBlock
    radius: Mm

    @property
    def layout_radius(self) -> Mm:
        """The radius of the screw insert and screw."""
        return self.radius

    def render_lid(self, asm: Assembler, places: Assembler.Places) -> None:
        """Render the lid in passed in places."""
        bottom_size = asm.plate_rc.size.to_vec3(0)
        bottom_offset = Assembler.Place(offset=Vec3(0, 0, -asm.plate_depth))
        bottom_bx = asm.place_bx(bottom_size, bottom_offset)
        bottom_asm = asm.make_sub(bottom_bx, z_dir=AxDir3.Z_MINUS)
        bottom_asm.place_block(self.lid, places, cut=True)

    def render_base(self, asm: Assembler, places: Assembler.Places) -> None:
        """Render the base in passed in places."""
        asm.place_block(self.base, places, cut=True)


class ScrewLidFastners(ScrewLidFastner, Enum):
    """A set of common screw and screw insert pairs for screw lids."""

    # see https:https://www.prusa3d.com/content/wysiwyg/fotky/cnc-k/sizes_chart.png
    # for a list of standard heat-set threaded inserts and their hole dimensions
    #
    # see https://engineersbible.com/countersunk-machine-ansi-metric/
    # for a list of standard countersunk metric screw hole dimensions
    M3X5_7 = (ScrewCountersinkBlock.M3X8, ScrewInsertBlock.M3X5_7, 5)
    """M3 screw with M3 x 5.7 insert block."""


@dataclass(frozen=True)
class MagnetLidFastner:
    """The lid fastner uses two magnets."""

    diameter: Mm
    depth: Mm
    gap: Mm = 0.1
    thickness: Mm = 1.9

    @property
    def layout_radius(self) -> Mm:
        """The radius of the magnets."""
        return self.diameter / 2 + self.gap + self.thickness

    def render_lid(self, asm: Assembler, places: Assembler.Places) -> None:
        """Render the lid in passed in places."""
        hole = CylinderBlock(self.diameter / 2 + self.gap, self.depth)
        asm.place_block(hole, places, cut=True)

    def render_base(self, asm: Assembler, places: Assembler.Places) -> None:
        """Render the base in passed in places."""
        hole = CylinderBlock(self.diameter / 2 + self.gap, self.depth)
        asm.place_block(hole, places, cut=True)


class MagnetLidFastners(MagnetLidFastner, Enum):
    """A set of fasteners using common lid sizes"""

    # see https://www.apexmagnets.com/magnets/metric-sizes
    # for a list of standard magnetic size.
    M4X2 = (4, 2)
    M6X2 = (6, 2)
    M6X3 = (6, 3)
