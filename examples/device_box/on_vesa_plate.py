"""Show a vesa plate for a device box with an apple TVs and screw fasteners."""

import gadget_box as gb

# A device box has an interior size, a style and a set of back_feature
PLATE_THICKNESS = 4.0

# features
tv_holder = gb.AppleTVHolder()
ps_stand = gb.FourStands(27, 61, gb.StandStyle(gb.ScrewInsertBlock.M2_5X3))
ps_stand_spacer = gb.EqualSpacer(ps_stand)
power_plug = gb.AdornHoles(
    gb.SlotCutout(20.6, 13.0),
    outset=gb.Vec2(3.1, 0),
    diameter=gb.ScrewHoleDiameters.M3,
    pattern=gb.AdornHoles.TWO_HORZ_HOLES,
    padding=0,
)
output_cutout = gb.CircleCutout(5)
vents = gb.Spacer(more_x=True, fill=gb.HexFill())
vesa_hole = gb.CylinderBlock(
    radius=gb.ScrewHoleDiameters.M4 / 2, height=8 + PLATE_THICKNESS
)
vesa_style = gb.StandStyle(hole=vesa_hole, extra=-PLATE_THICKNESS)
vesa = gb.FourStands(100, 100, vesa_style)

# Power supply device_box
box_plates = gb.DeviceBoxPlates(
    base=gb.FeaturePlate([[ps_stand]], layout=gb.RowLayout(place=gb.Dir2.X_PLUS)),
    back=gb.FeaturePlate([[vents]]),
    front=gb.FeaturePlate([[vents]]),
    right=gb.FeaturePlate([[vents]]),
    left=gb.FeaturePlate([[power_plug, gb.XSpacer(10), output_cutout]]),
)
device_box_size = gb.Vec3(45, 90, 35)
device_box_style = gb.DeviceBoxStyle(fastener=gb.ScrewLidFastners.M3X5_7)
device_box = gb.DeviceBoxBaseFeature(device_box_size, box_plates, device_box_style)

# the plate
plate_features = gb.FeaturePlate(
    [[tv_holder, gb.XSpacer(), device_box], [gb.YSpacer()], [vesa]],
    layout=gb.RowLayout(place=gb.Dir2.X_PLUS)
)
plate_style = gb.PlateStyle(radius=9)
plate_outline = gb.make_polyline(
    [
        [-110, 125],
        [110, 125],
        [110, -125],
        [2, -125],
        [2, -4],
        [-110, -4],
    ]
)
plate = gb.render_figure_plate(
    gb.PolyLineFigure(plate_outline, radius=3.5), plate_features, plate_style
)

# lid
_, lid = gb.render_device_box(device_box_size, style=device_box_style)
gb.show_multiple([plate, lid])

# export
plate.export_stl("outputs/vesa_plate.stl")
lid.export_stl("outputs/vesa_plate_lid.stl")
