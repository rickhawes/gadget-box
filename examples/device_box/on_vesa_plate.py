"""Show a vesa plate for a device box with an apple TVs and screw fasteners."""

import gadget_box as gb

# A device box has an interior size, a style and a set of back_feature

# features
tv_holder = gb.AppleTVHolder()
ps_stand = gb.FourStands(27, 61, gb.StandStyle(gb.ScrewInsertBlock.M2X3))
ps_stand_spacer = gb.EqualSpacer(ps_stand)
power_plug = gb.AdornHoles(
    gb.SlotCutout(20.6, 13.0),
    outset=gb.Vec2(2.7, 0),
    diameter=gb.ScrewHoleDiameters.M3,
    pattern=gb.AdornHoles.TWO_HORZ_HOLES,
    padding=0,
)
output_cutout = gb.CircleCutout(5)
vents = gb.Spacer(more_x=True, fill=gb.HexFill())
vesa_holes = gb.AdornHoles(
    feature=None,
    outset=gb.Vec2(50, 50),
    diameter=gb.ScrewHoleDiameters.M4,
    pattern=gb.AdornHoles.CORNER_HOLES,
    padding=5.0,
)

# Power supply device_box
box_plates = gb.DeviceBoxPlates(
    base=gb.FeaturePlate([[ps_stand]]),
    back=gb.FeaturePlate([[power_plug]]),
    front=gb.FeaturePlate([[output_cutout]]),
    right=gb.FeaturePlate([[vents]]),
    left=gb.FeaturePlate([[vents]]),
)
device_box_size = gb.Vec3(45, 90, 35)
device_box_style = gb.DeviceBoxStyle(fastener=gb.ScrewLidFastners.M3X5_7)
device_box = gb.DeviceBoxBaseFeature(device_box_size, box_plates, device_box_style)

# the plate
plate_features = gb.FeaturePlate(
    [[tv_holder, gb.XSpacer(), device_box], [gb.YSpacer()], [vesa_holes]],
    layout=gb.RowLayout(),
)
plate_style = gb.PlateStyle(radius=9)
plate = gb.render_basic_plate(gb.Vec2(180, 250), plate_features, plate_style)

# lid
_, lid = gb.render_device_box(device_box_size, style=device_box_style)
gb.show_multiple([plate, lid])

# export
plate.export_stl("outputs/vesa_plate.stl")
lid.export_stl("outputs/vesa_plate_lid.stl")
