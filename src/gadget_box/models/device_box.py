"""A basic device enclosure with a base and a lid done as a model or features."""

from dataclasses import dataclass
from typing import Sequence

from gadget_box.core import (
    Assembler,
    Ax3,
    AxDir3,
    Bx,
    CutoutFigure,
    ExtrudedBlock,
    FeatureDesiredSize,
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

    thickness: Mm = 4.0
    """the base of the box"""
    lip_depth: Mm = 2.0
    """Depth of the lip of the lid."""
    lip_gap: Mm = 0.15
    """Gap in the lip of the lid."""
    fastener: LidFastener = NoLidFastener()
    """Magnet parameters for lid and corners."""


@dataclass(frozen=True)
class DeviceBoxPlates:
    """The set of plates for the device box. One for each side."""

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
        to_plate = {
            AxDir3.TOP: self.lid,
            AxDir3.BOTTOM: self.base,
            AxDir3.LEFT: self.left,
            AxDir3.RIGHT: self.right,
            AxDir3.FRONT: self.front,
            AxDir3.BACK: self.back,
        }
        return to_plate.get(axdir, None)


def render_device_box(
    interior_size: Vec3,
    plates: DeviceBoxPlates = DeviceBoxPlates(),
    style: DeviceBoxStyle = DeviceBoxStyle(),
) -> tuple[Rendering, Rendering]:
    """Assemble a basic device box as a base and a lid rendering.

    The walls and corner posts increase the exterior size of the box. 
    The box can have no, screw and magnetic fasteners.
    
    Args:
        interior_size (Vec3): The interior volume excluding the walls and corners
        plates (DeviceBoxPlates): The feature plate for each side.
        style (DeviceBoxStyle): All the information about box

    See Also:
        `DeviceBoxLidFeature` for the lid as a feature
        `DeviceBoxBaseFeature` for the base as a feature
    """
    _, _, outer_outline = _common_figures(interior_size, style)

    # lid
    lid_base = ExtrudedBlock(outer_outline, style.thickness)
    lid_asm = Assembler.make_with_block(lid_base)
    lid_feature = DeviceBoxLidFeature(interior_size, plates.lid, style)
    lid_feature.render(lid_asm)

    base_block = ExtrudedBlock(outer_outline, style.thickness)
    box_asm = Assembler.make_with_block(base_block)
    box_feature = DeviceBoxBaseFeature(interior_size, plates, style)
    box_feature.render(box_asm)
    return box_asm.render(label="box"), lid_asm.render(label="lid")


@dataclass(frozen=True)
class DeviceBoxLidFeature:
    """The lid as a feature on a plate.

    See Also:
        `render_device_box` for the full model.
        `DeviceBoxBaseFeature` for the companion base.
    """

    interior_size: Vec3
    """The interior size of the box."""
    plate: FeaturePlate | None = None
    """The features on the lid."""
    style: DeviceBoxStyle = DeviceBoxStyle()
    """The box style."""

    def desired_size(self) -> FeatureDesiredSize:
        """
        Return the desired size of plate for rendering..
        """
        return FeatureDesiredSize(_outside_size(self.interior_size, self.style))

    def render(self, asm: Assembler) -> None:
        """
        Render the feature into the passed in Assembler.
        """
        _, _, outer_outline = _common_figures(self.interior_size, self.style)
        lip_block = TubeBlock(
            outer_outline,
            -(self.style.thickness / 2 - self.style.lip_gap),  # sub the lip gap
            self.style.lip_depth,
        )
        places = _fastener_places(self.interior_size, self.style)
        self.style.fastener.render_lid(asm, places)
        asm.place_block(lip_block)
        # add features if present
        if self.plate is not None:
            area = Rc(self.interior_size.to_2d(), asm.plate_rc.center)
            self.plate.render_features(asm, GridLayout(), area)


@dataclass(frozen=True)
class DeviceBoxBaseFeature:
    """The base as a feature on a plate.

    See Also:
        `render_device_box` for the full model.
        `DeviceBoxLidFeature` for the companion lid.
    """

    interior_size: Vec3
    """The interior size of the box."""
    plates: DeviceBoxPlates = DeviceBoxPlates()
    """The features on the lid."""
    style: DeviceBoxStyle = DeviceBoxStyle()
    """The box style."""

    def desired_size(self) -> FeatureDesiredSize:
        """
        Return the desired size of plate for rendering..
        """
        return FeatureDesiredSize(_outside_size(self.interior_size, self.style))

    def render(self, asm: Assembler) -> None:
        """
        Render the feature into the passed in Assembler.
        """

        def add_base_features(base_asm: Assembler) -> None:
            if self.plates.base is not None:
                area = Rc(self.interior_size.to_2d(), base_asm.plate_rc.center)
                self.plates.base.render_features(base_asm, GridLayout(), area)

        def add_walls(base_asm: Assembler) -> None:
            wall_base_figure = CutoutFigure(outer_outline, inner_outline)
            wall_dz = self.interior_size.z - self.style.lip_depth
            wall_base_block = ExtrudedBlock(wall_base_figure, wall_dz)
            lip_asm = base_asm.stack_block(wall_base_block)
            # add lip
            lip_figure = CutoutFigure(lip_outline, inner_outline)
            lip_block = ExtrudedBlock(lip_figure, self.style.lip_depth)
            top_asm = lip_asm.stack_block(lip_block)
            # add fasteners
            places = _fastener_places(self.interior_size, self.style)
            self.style.fastener.render_base(top_asm, places)

        # add wall features or holes
        def add_wall_features(base_asm: Assembler) -> None:
            cx = cy = self.style.fastener.layout_radius * 2
            dz = self.interior_size.z
            base_size = _outside_size(self.interior_size, self.style).to_vec3(
                self.interior_size.z
            )
            walls_bx = Bx(base_size.x, base_size.y, dz, 0, 0, dz / 2)
            for wall_dir in [AxDir3.LEFT, AxDir3.RIGHT, AxDir3.FRONT, AxDir3.BACK]:
                if (plate := self.plates.by_dir(wall_dir)) is not None:
                    wall_bx = walls_bx.side_bx(wall_dir, depth=self.style.thickness)
                    inset_wall_bx = _resize_bx_along_axis(
                        wall_bx,
                        Vec3(-2 * cx, -2 * cy, 0),
                        wall_dir.to_ax3(),
                    )
                    wall_asm = base_asm.make_sub(inset_wall_bx, wall_dir.to_opposite())
                    plate.render_features(wall_asm, GridLayout())

        inner_outline, lip_outline, outer_outline = _common_figures(
            self.interior_size, self.style
        )
        add_base_features(asm)
        add_walls(asm)
        add_wall_features(asm)


def _outside_size(interior_size: Vec3, style: DeviceBoxStyle) -> Vec2:
    """The outside plate size."""
    wt = style.thickness
    cx = cy = style.fastener.layout_radius * 2
    return interior_size.to_2d() + 2 * Vec2(cx, cy) + 2 * Vec2(wt, wt)


def _common_figures(size: Vec3, style: DeviceBoxStyle) -> tuple[Figure, Figure, Figure]:
    """Create the inner, lip, and outer outline figures."""
    wt = style.thickness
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
