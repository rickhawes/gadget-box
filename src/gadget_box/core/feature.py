"""Classes for specifying features of a `Model`.

Features are generally related to specific devices. Features are
laid out on a plate, a flat area on a model.

See Also:
    `Layout` - Classes to place features on a plate.
"""

from abc import ABC, abstractmethod
from collections.abc import Sequence
from dataclasses import dataclass
from typing import NamedTuple, TypeAlias

from gadget_box.core.geometry import AxDir3

from .assembler import Assembler
from .geometry import Mm, Vec2


class Feature(ABC):
    """
    Base class for all features of a `Model`.
    """

    @dataclass(frozen=True)
    class DesiredSize:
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

    @abstractmethod
    def desired_size(self) -> DesiredSize:
        """
        Return the desired size of plate for rendering.
        The part will always get at least the minimum size of the plate.

        Returns:
            DesiredSize: The minimum size and the expand flag of the plate for
                rendering.
        """

    @abstractmethod
    def render(self, asm: Assembler) -> None:
        """
        Render the feature into the passed in Assembler.

        Args:
            asm (Assembler): The Assembler receives the pieces of the feature
        """


FeatureList: TypeAlias = Sequence[Sequence[Feature]]
"""A row-column sequence of features."""


class Plate(NamedTuple):
    """Specify a feature set for a side of a box.

    Args:
        features (FeatureList): The features to place on the plate.
        plate_outset (Vec2): The outset from the standard plate size. Optional.
    """

    features: FeatureList
    plate_outset: Vec2 | None = None


PlateDict: TypeAlias = dict[AxDir3, Plate]
"""A dictionary of sides and plates."""


@dataclass(frozen=True)
class Rib:
    """
    Represents a rib (width and depth) on a part or shape
    """

    width: Mm
    depth: Mm
