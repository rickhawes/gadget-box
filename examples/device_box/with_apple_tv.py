"""Show a device box with an apple TVs and screw fasteners."""

import gadget_box as gb

# A device box has an interior size, a style and a set of back_features
size = gb.Vec3(160, 110, max(gb.AppleTVDims.HEIGHT, 35))
style = gb.DeviceBoxStyle(fastener=gb.ScrewLidFastners.M3X5_7)

# features
tv_holder = gb.AppleTVHolder()
ps_stand = gb.FourStands(27, 61, gb.StandStyle(gb.ScrewInsertBlock.M2_5X4))
ps_stand_spacer = gb.EqualSpacer(ps_stand)
power = gb.AdornHoles(
    gb.SlotCutout(20.6, 13.0),
    gb.Vec2(2.8, 0),
    gb.ScrewHoleDiameters.M3,
    gb.AdornHoles.TWO_HORZ_HOLES,
)
slot = gb.SlotCutout(25, 10)
vents = gb.Spacer(more_x=True, fill=gb.HexFill())
even_layout = gb.RowLayout(equal_widths=True)

# place features 
features = gb.PlateDict(
    {
        # lid
        gb.AxDir3.TOP: gb.FeaturePlate(
            [[tv_holder, ps_stand_spacer]],
            layout=gb.GridLayout(place=gb.Dir2.Y_MINUS),
            outset=gb.Vec2(0, 10),
        ),
        gb.AxDir3.BOTTOM: gb.FeaturePlate(
            [[ps_stand, tv_holder]],
            layout=gb.GridLayout(place=gb.Dir2.Y_MINUS),
            outset=gb.Vec2(0, 10),
        ),
        gb.AxDir3.BACK: gb.FeaturePlate(
            [[power, slot, gb.XSpacer()]], layout=even_layout
        ),
        gb.AxDir3.RIGHT: gb.FeaturePlate([[vents]]),
        gb.AxDir3.LEFT: gb.FeaturePlate([[vents]]),
    }
)

box, lid = gb.render_device_box(size, features, style)
gb.show_multiple([box, lid])

box.export_stl("outputs/device_box_apple_tv.stl")
lid.export_stl("outputs/device_box_apple_tv_lid.stl")
