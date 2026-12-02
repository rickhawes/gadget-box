"""
3D blocks for models and features.

The stacking of blocks is core contruction technique for features and models.

See Also:
    `Figure` - for the 2d primatives used to make blocks.
    `Assembler` - to place blocks on top of each other
"""

import functools
import pathlib
from dataclasses import dataclass
from typing import Any, Protocol, Sequence, runtime_checkable

import build123d as bd

from .corners import Corners
from .figures import Figure, RectangleFigure, RingFigure
from .geometry import Degree, Mm, Vec2, Vec3
from .hole_patterns import HolePattern
from .piece import Piece
from .resources import ResourcePath

#
# region Block interface and the generic ExtrudedBlock
#


@runtime_checkable
class Block(Protocol):
    """Protocol for 3d shapes which are composed by an `Assembler`"""

    @property
    def size(self) -> Vec3:
        """Returns the size of the shape in 3d."""
        ...

    def render(self, cut: bool = False) -> Piece:
        """Extrudes the shape centered on the plane and the z-axis of the plane.

        Args:
            cut (bool) - Whether the piece is in add or subtract mode.
        """
        ...


class ExtrudedBlock:
    """A prism block is an extrusion of a 2d figure.

    Attributes:
        figure: Base 2d figure
        amount: Depth of the extrusion
        taper: The degree of taper. Default 0.

    See Also:
        Figure - For figures that can be extruded
    """

    figure: Figure
    amount: Mm
    taper: Degree

    def __init__(self, figure: Figure, amount: Mm, taper: Degree = 0) -> None:
        self.figure = figure
        self.amount = amount
        self.taper = taper

    @property
    def size(self) -> Vec3:
        """Size of the block."""
        size2d = self.figure.size
        return Vec3(size2d.x, size2d.y, self.amount)

    def render(self, cut: bool = False) -> Piece:
        """Render the block as a Piece."""
        extrusion = bd.extrude(self.figure.sketch(), self.amount, taper=self.taper)
        part = bd.Location((0, 0, -self.amount / 2)) * extrusion
        return Piece(part, cut)


@dataclass
class HolePatternBlock:
    """A block that just contains the hole pattern.

    Useful to cut out of a plate. Note that this operation will happen in 3d
    which is typically less efficent than doing this in 3d.
    """

    width: Mm
    height: Mm
    depth: Mm
    hole_pattern: HolePattern

    @property
    def size(self) -> Vec3:
        """Size of the block."""
        return Vec3(self.width, self.height, self.depth)

    def render(self, cut: bool = False) -> Piece:
        """Render the block as a Piece."""
        single_hole = bd.extrude(self.hole_pattern.sketch(), self.depth)
        holes = bd.Part(
            self.hole_pattern.locations(Vec2(self.width, self.height)) * single_hole
        )
        return Piece(bd.Location((0, 0, -self.depth / 2)) * holes, cut)


# endregion
#
# region Specific block classes
#


@dataclass(init=False)
class BoxBlock(ExtrudedBlock):
    """A basic box block with no rounding.

    See Also:
        `PlateBlock` - If rounding is needed
    """

    def __init__(self, dx: Mm, dy: Mm, dz: Mm) -> None:
        super().__init__(RectangleFigure(dx, dy), dz)


@dataclass
class ConeBlock:
    """A cone block with a circular top and base.

    See Also:
        `CylinderBlock` - for zero taper cones.
    """

    base_radius: Mm
    top_radius: Mm
    height: Mm

    @property
    def size(self) -> Vec3:
        """Size of the block."""
        max_radius = max(self.base_radius, self.top_radius)
        return Vec3(2 * max_radius, 2 * max_radius, self.height)

    def render(self, cut: bool = False) -> Piece:
        """Render the block as a Piece."""
        part = bd.Location((0, 0, self.height / 2)) * bd.Cone(
            self.base_radius, self.top_radius, self.height
        )
        return Piece(part, cut)


@dataclass
class CylinderBlock:
    """A cylinder block.

    See Also:
        `ConeBlock` - for tapered cyclinder
    """

    radius: Mm
    height: Mm

    @property
    def size(self) -> Vec3:
        """Size of the block."""
        return Vec3(2 * self.radius, 2 * self.radius, self.height)

    def render(self, cut: bool = False) -> Piece:
        """Render the block as a Piece."""
        return Piece(bd.Cylinder(self.radius, self.height), cut)


@dataclass(init=False)
class CounterSinkBlock:
    """CounterSink shaped block.

    Has a top lip cylinder, a 90 degree cone, and hole. Useful
    for countersink screw holes.
    """

    hole_diameter: Mm
    length: Mm
    top_diameter: Mm
    top_length: Mm = 0

    def __init__(
        self, hole_diameter: Mm, length: Mm, top_diameter: Mm, top_length: Mm = 0
    ):
        if top_diameter < hole_diameter:
            raise ValueError("top_diameter must be greater than hole_diameter")
        if length < (top_diameter - hole_diameter):
            raise ValueError("length must be greater than top cone height")

        self.hole_diameter = hole_diameter
        self.length = length
        self.top_diameter = top_diameter
        self.top_length = top_length

    @property
    def size(self) -> Vec3:
        """Size of the block."""
        return Vec3(self.top_diameter, self.top_diameter, self.length)

    def render(self, cut: bool = False) -> Piece:
        """Render the block as a Piece."""
        # assume 90 angle
        top_z = self.length / 2 - self.top_length / 2
        if self.top_length > 0:
            top = bd.Location((0, 0, top_z)) * bd.Cylinder(
                self.top_diameter / 2, self.top_length
            )
        else:
            top = None
        cone_dz = (self.top_diameter - self.hole_diameter) / 2
        cone_z = (self.length - cone_dz - 2 * self.top_length) / 2
        cone = bd.Location((0, 0, cone_z)) * bd.Cone(
            top_radius=self.top_diameter / 2,
            bottom_radius=self.hole_diameter / 2,
            height=cone_dz,
        )
        cyl_dz = self.length - cone_dz - self.top_length
        cyl_z = cyl_dz / 2 - self.length / 2
        cyl = bd.Location((0, 0, cyl_z)) * bd.Cylinder(self.hole_diameter / 2, cyl_dz)
        parts = [cone, cyl] if top is None else [top, cone, cyl]
        return Piece(bd.Part(parts), cut=cut)


class PlateBlock(ExtrudedBlock):
    """A extruded Rectangle figure

    See Also:
        BoxBlock - If rounding, holes and corners is not needed
    """

    def __init__(
        self,
        width: Mm,
        height: Mm,
        depth: Mm,
        corners: Mm | Corners | None = None,
        holes: HolePattern | None = None,
    ) -> None:
        super().__init__(RectangleFigure(width, height, corners, holes), depth)


class ImportBlock:
    """An block formed from a BREP file or an STL file.

    BREP files are imported rapidly, while STL files are converted to a
    BREP model using the `Mesher` library which may take some time.
    STL files can be converted to a BREP model using the `import_stl.py` script.
    """

    BREP_SUFFIX: str = ".brep"
    STL_SUFFIX: str = ".stl"

    resource: ResourcePath

    def __init__(self, resource: ResourcePath) -> None:
        """
        Initialize the ImportBlock with the given path or asset
        name and optional parameters.
        """
        if resource.suffix not in (self.BREP_SUFFIX, self.STL_SUFFIX):
            raise ValueError(f"Invalid suffix: {resource.suffix}")
        self.resource = resource

    @functools.cached_property
    def shape(self) -> bd.Shape[Any]:  # pyrefly: ignore
        """
        Returns the shape of the part. Cached to avoid re-importing.
        """

        def convert_stl(path: pathlib.Path) -> bd.Shape[Any]:
            # Import the STL file and center it around the bounding box
            importer = bd.Mesher(unit=bd.Unit.MM)
            full_mesh = importer.read(path)[0]
            center = bd.Shape.combined_center(
                [full_mesh],
                center_of=bd.CenterOf.BOUNDING_BOX,
            )
            center_loc = bd.Location((-center.X, -center.Y, -center.Z))
            centered_mesh = full_mesh.move(center_loc)
            return centered_mesh

        def import_path(path: bd.Path) -> bd.Shape[Any]:
            match path.suffix:
                case self.STL_SUFFIX:
                    return convert_stl(path)
                case self.BREP_SUFFIX:
                    return bd.import_brep(path)
                case _:
                    raise ValueError(f"Unexpected file suffix: {path.suffix}")

        with self.resource.use() as path:
            return import_path(path)

    @functools.cached_property
    def size(self) -> Vec3:
        """
        Returns the size of the import. Cached to avoid recomputing.
        """
        bbox = self.shape.bounding_box()
        assert bbox.center() == bd.Vector(0, 0, 0), (
            f"Imported part is not centered: {bbox.center()}"
        )
        return Vec3(bbox.size.X, bbox.size.Y, bbox.size.Z)

    def render(self, cut: bool = False) -> Piece:
        """Render the block as a Piece."""
        return Piece(self.shape.solid(), cut)


@dataclass
class StackBlock:
    """TODO: Make dir and align work features for this stack"""

    blocks: Sequence[Block]

    @property
    def size(self) -> Vec3:
        """Size of the block."""
        return Vec3(
            max(e.size.x for e in self.blocks),
            max(e.size.y for e in self.blocks),
            sum(e.size.z for e in self.blocks),
        )

    def render(self, cut: bool = False) -> Piece:
        """Render the block as a Piece."""
        size = self.size
        stack_dz = -size.z / 2
        locs: list[bd.Location] = []
        for blk in self.blocks:
            locs.append(bd.Location((0, 0, stack_dz + blk.size.z / 2)))
            stack_dz += blk.size.z
        # merge all blocks at once to reduce build123d merge overhead
        stack = bd.Part(
            [loc * blk.render(cut=False).part for loc, blk in zip(locs, self.blocks)]
        )
        return Piece(stack, cut=cut)


class TubeBlock(ExtrudedBlock):
    """Using the `base` figure create extruded ring block.

    Attributes:
        base (Figure) - base figure for the tubes inner shape
        thickness (Mm) - thickness of the tube's walls
        depth (Mm) - the z-dimension of the tube.
    """

    def __init__(self, base: Figure, thickness: Mm, depth: Mm) -> None:
        super().__init__(RingFigure(base, thickness), depth)


# endregion
