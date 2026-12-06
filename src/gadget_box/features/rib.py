"""Define a rib size for rib adornment to a feature or a model."""

from dataclasses import dataclass
from typing import ClassVar

from gadget_box.core import Mm


@dataclass(frozen=True)
class Rib:
    """
    Represents a rib (width and depth) on a feature or a model.
    """

    width: Mm
    """Width/thickness of the rib"""
    depth: Mm
    """Height/depth of the rib above the plate."""

    STD: ClassVar["Rib"]
    """The standard Rib size works with faceplates and features."""


Rib.STD = Rib(width=2.0, depth=1.0)
# define a STD size that is used by both models and features
