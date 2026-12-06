"""Classes for specifying features of a `Model`.

Features are generally related to specific devices. Features are
laid out on a plate, a flat area on a model.

See Also:
    `Layout` - Classes to place features on a plate.
"""

from dataclasses import dataclass
from typing import Protocol, Sequence, TypeAlias, runtime_checkable

from .assembler import Assembler
from .geometry import Mm, Vec2


@dataclass(frozen=True)
class FeatureDesiredSize:
    """
    Represents the desired size of a `ModelPart` on a plate.
    Contains the minimum size and a flag if the feature wants more space than the
    minimum size.
    """

    min_size: Vec2
    """The minimum size of the plate for rendering."""
    more_x: bool = False
    """Whether the part wants more space than the minimum size."""
    more_y: bool = False
    """Whether the part wants more space than the minimum size."""


@runtime_checkable
class Feature(Protocol):
    """
    Protocol for features that can be added to a `Model`.
    """

    def desired_size(self) -> FeatureDesiredSize:
        """
        Return the desired size of plate for rendering.
        The part will always get at least the minimum size of the plate.

        Returns:
            DesiredSize: The minimum size and the expand flag of the plate for
                rendering.
        """

    def render(self, asm: Assembler) -> None:
        """
        Render the feature into the passed in Assembler.

        Args:
            asm (Assembler): The Assembler receives the pieces of the feature
        """


FeatureList: TypeAlias = Sequence[Sequence[Feature]]
"""A row-column sequence of features."""


@dataclass(frozen=True)
class Rib:
    """
    Represents a rib (width and depth) on a feature.
    """

    width: Mm
    """Width/thickness of the rib"""
    depth: Mm
    """Hieght/depth of the rib above the plate."""


# @dataclass(frozen=True)
# class HolePair:
#     """
#     A pair of holes in X or Y axis
#     """

#     distance: Mm
#     """Distance between the hole centers."""
#     radius: Mm
#     """The radius of the hole"""
#     axis: Ax2 = Ax2.X
#     """The axis x or y for the holes."""
