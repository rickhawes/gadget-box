"""A basic device enclosure."""

from dataclasses import dataclass
from typing import Sequence

from gadget_box.core import (
    Assembler,
    Ax3,
    AxDir3,
    Bx,
    CutoutFigure,
    ExtrudedBlock,
    FeaturePlate,
    Figure,
    GridLayout,
    Mm,
    Rc,
    RectangleFigure,
    Rendering,
    RoundedInsetCorners,
    TubeBlock,
    Vec2,
    Vec3,
)

from .lid_fastners import LidFastener, NoLidFastener


@dataclass(frozen=True)
class DeviceBoxStyle:
    """The set of parameters for the box."""

    @dataclass(frozen=True)
    class Base:
        """Base style"""

        thickness: Mm = 4.0
        """the base of the box"""

    @dataclass(frozen=True)
    class Wall:
        """Wall style parameters."""

        thickness: Mm = 4.0
        """The thickness of the wall. Divided for the lip."""

    @dataclass(frozen=True)
    class Lid:
        """Lid style"""

        thickness: Mm = 4.0
        """Thickness of the lid"""
        lip_depth: Mm = 2.0
        """Depth of the lip of the lid."""
        lip_gap: Mm = 0.15
        """Gap in the lip of the lid."""

    base: Base = Base()
    """Base parameters."""
    wall: Wall = Wall()
    """Wall and corner parameters"""
    lid: Lid = Lid()
    """Lid and lip parameters."""
    fastener: LidFastener = NoLidFastener()
    """Magnet parameters for lid and corners."""


@dataclass(frozen=True)
class DeviceBoxPlates:
    """The set of plates for the device box."""

    base: FeaturePlate | None = None
    """The base feature plate."""
    lid: FeaturePlate | None = None
    """The lid feature plate."""
    right: FeaturePlate | None = None
    """The right (x+) wall feature plate."""
    left: FeaturePlate | None = None
    """The left (x-) wall feature plate."""
    back: FeaturePlate | None = None
    """The back wall feature plate."""
    front: FeaturePlate | None = None
    """The front wall feature plate."""

    def by_dir(self, axdir: AxDir3) -> FeaturePlate | None:
        """Return the feature plate associated with a direction."""
        match axdir:
            case AxDir3.TOP:
                return self.lid
            case AxDir3.BOTTOM:
                return self.base
            case AxDir3.LEFT:
                return self.left
            case AxDir3.RIGHT:
                return self.right
            case AxDir3.FRONT:
                return self.front
            case AxDir3.BACK:
                return self.back


def render_device_box(
    interior_size: Vec3,
    plates: DeviceBoxPlates = DeviceBoxPlates(),
    style: DeviceBoxStyle = DeviceBoxStyle(),
) -> tuple[Rendering, Rendering]:
    """Assemble a basic device box with a base and a lid.

    The walls and corner posts increase the exterior volume of the box.

    Args:
        interior_size (Vec3): The interior volume excluding the walls and corner insets
        plates: The feature plate for each side. Optional.
        style (DeviceBoxStyle): All the information about box
    """
    box_asm = _assemble_box(interior_size, plates, style)
    lid_asm = _assemble_lid(interior_size, plates, style)
    return box_asm.render(label="box"), lid_asm.render(label="lid")


def _assemble_lid(
    interior_size: Vec3, plates: DeviceBoxPlates, style: DeviceBoxStyle
) -> Assembler:
    """Create an assembler for the lid."""
    _, _, outer_outline = _common_figures(interior_size, style)

    base_block = ExtrudedBlock(outer_outline, style.lid.thickness)
    lip_block = TubeBlock(
        outer_outline,
        -(style.wall.thickness / 2 - style.lid.lip_gap),  # sub the lip gap
        style.lid.lip_depth,
    )
    asm = Assembler.make_with_block(base_block)
    style.fastener.render_lid(asm, _fastener_places(interior_size, style))
    asm.place_block(lip_block)
    # add features if present
    if plates.lid is not None:
        area = Rc(interior_size.to_2d(), asm.plate_rc.center)
        plates.lid.render_features(asm, GridLayout(), area)

    return asm


def _assemble_box(
    interior_size: Vec3, plates: DeviceBoxPlates, style: DeviceBoxStyle
) -> Assembler:
    """Create an assembler for the base with a lip for the lid"""

    def add_base_features(base_asm: Assembler) -> None:
        if plates.base is not None:
            area = Rc(interior_size.to_2d(), base_asm.plate_rc.center)
            plates.base.render_features(base_asm, GridLayout(), area)

    # add walls
    def add_walls(base_asm: Assembler) -> None:
        wall_base_block = ExtrudedBlock(
            CutoutFigure(outer_outline, inner_outline),
            interior_size.z - style.Lid.lip_depth,
        )
        lip_asm = base_asm.stack_block(wall_base_block)
        # add lip
        wall_lip_block = ExtrudedBlock(
            CutoutFigure(lip_outline, inner_outline), style.Lid.lip_depth
        )
        top_asm = lip_asm.stack_block(wall_lip_block)
        # add fasteners
        style.fastener.render_base(top_asm, _fastener_places(interior_size, style))

    # add wall features or holes
    def add_wall_features(base_asm: Assembler) -> None:
        cx = cy = style.fastener.layout_radius * 2
        dz = interior_size.z
        base_size = base_asm.plate_bx.size
        walls_bx = Bx(base_size.x, base_size.y, dz, 0, 0, dz / 2)
        for wall_dir in [AxDir3.LEFT, AxDir3.RIGHT, AxDir3.FRONT, AxDir3.BACK]:
            if (plate := plates.by_dir(wall_dir)) is not None:
                wall_bx = walls_bx.side_bx(wall_dir, depth=style.wall.thickness)
                inset_wall_bx = _resize_bx_along_axis(
                    wall_bx,
                    Vec3(-2 * cx, -2 * cy, 0),
                    wall_dir.to_ax3(),
                )
                wall_asm = base_asm.make_sub(inset_wall_bx, wall_dir.to_opposite())
                plate.render_features(wall_asm, GridLayout())

    inner_outline, lip_outline, outer_outline = _common_figures(interior_size, style)
    base_asm = Assembler.make_with_block(
        ExtrudedBlock(outer_outline, style.base.thickness)
    )
    add_base_features(base_asm)
    add_walls(base_asm)
    add_wall_features(base_asm)

    return base_asm


def _common_figures(size: Vec3, style: DeviceBoxStyle) -> tuple[Figure, Figure, Figure]:
    """Create the inner, lip, and outer outline figures."""
    wt = style.wall.thickness
    cx = cy = style.fastener.layout_radius * 2

    inner_r = style.fastener.layout_radius
    inner_size = size.to_2d() + 2 * Vec2(cx, cy)
    lip_r = inner_r + 0.5 * wt
    lip_size = inner_size + Vec2(wt, wt)
    outer_r = lip_r + 0.5 * wt
    outer_size = lip_size + Vec2(wt, wt)

    # common figures
    c = RoundedInsetCorners(cx, cy) if cx > 0 and cy > 0 else None
    inner_outline = RectangleFigure(inner_size.x, inner_size.y, corners=c)
    lip_outline = RectangleFigure(lip_size.x, lip_size.y, lip_r)
    outer_outline = RectangleFigure(outer_size.x, outer_size.y, outer_r)
    return inner_outline, lip_outline, outer_outline


def _fastener_places(size: Vec3, style: DeviceBoxStyle) -> Sequence[Assembler.Place]:
    """Return a list of asmemblers placed at the corners for fasteners"""
    r = style.fastener.layout_radius
    mag_rc = Rc(size.to_2d() + Vec2(2 * r, 2 * r))
    return Assembler.Place.make_at_corners(mag_rc)


def _resize_bx_along_axis(bx: Bx, amount: Vec3, axis: Ax3) -> Bx:
    """Resize the bx but not in the axis direction."""
    match axis:
        case Ax3.X:
            return Bx(bx.size + Vec3(0, amount.y, amount.z), bx.center)
        case Ax3.Y:
            return Bx(bx.size + Vec3(amount.x, 0, amount.z), bx.center)
        case Ax3.Z:
            return Bx(bx.size + Vec3(amount.x, amount.y, 0), bx.center)
