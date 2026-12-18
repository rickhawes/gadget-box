"""Sizes and blocks for common screws, insets and magnets used in 3D printing."""

from enum import Enum

from gadget_box.core import CounterSinkBlock, CylinderBlock


class ScrewHoleDiameters(float, Enum):
    """Standard screw hole diameters with a gap"""

    M2 = 2.2
    """Hole for a M2 screw."""
    M3 = 3.2
    """Hole for a M3 screw."""
    M4 = 4.2
    """Hole for a M4 screw."""
    M5 = 5.2
    """Hole for a M5 screw."""
    M6 = 6.2
    """Hole for a M6 screw."""


class ScrewHoleBlock(CylinderBlock, Enum):
    """Holes for a screws of specific lenghths."""

    M2X10 = (2.1, 10)
    """Hole for a M2x8 screw."""
    M3X10 = (3.1, 10)
    """Hole for a M2x8 screw."""
    M4X10 = (4.1, 10)
    """Hole for a M4x10 screw."""
    M5X10 = (5.1, 10)
    """Hole for a M5x10 screw."""
    M6X10 = (6.1, 10)
    """Hole for a M6x10 screw."""


class MagnetBlock(CylinderBlock, Enum):
    """A set of fasteners using common lid sizes"""

    # see https://www.apexmagnets.com/magnets/metric-sizes
    # for a list of standard magnetic size.
    #
    M4X2 = (4, 2)
    """4 x 2 mm disc magnet hole"""
    M6X2 = (6, 2)
    """6 x 2 mm disc magnet hole"""
    M6X3 = (6, 3)
    """6 x 3 mm disc magnet hole"""


class ScrewInsertBlock(CylinderBlock, Enum):
    """Blocks for standard heat-set threaded inserts."""

    # see https://www.prusa3d.com/content/wysiwyg/fotky/cnc-k/sizes_chart.png
    # for a list of standard heat-set threaded inserts and their hole dimensions
    #
    M2X2 = (1.55, 3.0)
    """M2 x 2mm heat-set insert."""
    M2X3 = (1.55, 4.0)
    """M2 x 3mm heat-set insert."""
    M2_5X3 = (1.8, 4.0)
    """M2.5 x 4mm heat-set insert."""
    M2_5X4 = (1.8, 5.0)
    """M2.5 x 4mm heat-set insert."""
    M3X3 = (2.0, 4.0)
    """M3 x 3mm heat-set insert."""
    M3X5_7 = (2.0, 6.7)
    """M3 x 5.7mm heat-set insert."""
    M4X4 = (2.8, 5.0)
    """M4 x 4mm heat-set insert."""
    M4X8_1 = (2.8, 9.1)
    """M4 x 8.1mm heat-set insert."""


class ScrewCountersinkBlock(CounterSinkBlock, Enum):
    """Blocks for a standard metric screw hole."""

    # see https://engineersbible.com/countersunk-machine-ansi-metric/
    # for a list of standard countersunk metric screw hole dimensions
    #
    M2_5X8 = (2.7, 8, 5.5, 0.6)
    """M2.5 x 8mm countersunk screw hole."""
    M2_5X16 = (2.7, 16, 5.5, 0.6)
    """M2.5 x 8mm countersunk screw hole."""
    M3X8 = (3.2, 8, 6.2, 0.6)
    """M3 x 8mm countersunk screw hole."""
    M3X12 = (3.2, 12, 6.2, 0.6)
    """M3 x 12mm countersunk screw hole."""
    M3X20 = (3.2, 20, 6.2, 0.6)
    """M3 x 20mm countersunk screw hole."""
