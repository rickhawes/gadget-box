"""Show a device box with an apple TVs and screw fasteners."""

import gadget_box as gb

# A device box has an interior size, a style and a set of back_features
size = gb.Vec3(140, 110, gb.AppleTVDims.HEIGHT)

style = gb.DeviceBoxStyle(fastener=gb.ScrewLidFastners.M3X5_7)

features = gb.PlateDict(
    {
        gb.AxDir3.TOP: gb.FeaturePlate(
            [[gb.XSpacer(), gb.AppleTVHolder()]],
            layout=gb.GridLayout(place=gb.Dir2.Y_MINUS),
            outset=gb.Vec2(0, 14),
        ),
        gb.AxDir3.BOTTOM: gb.FeaturePlate(
            [[gb.XSpacer(), gb.AppleTVHolder()]],
            layout=gb.GridLayout(place=gb.Dir2.Y_MINUS),
            outset=gb.Vec2(0, 14),
        ),
        gb.AxDir3.BACK: gb.FeaturePlate([[gb.CircleCutout(10)]]),
        gb.AxDir3.RIGHT: gb.FeaturePlate(
            [[gb.Spacer(more_x=True, hole_pattern=gb.HexFill())]]
        ),
        gb.AxDir3.LEFT: gb.FeaturePlate(
            [[gb.Spacer(more_x=True, hole_pattern=gb.HexFill())]]
        ),
    }
)

box, lid = gb.render_device_box(size, features, style)
gb.show_multiple([box, lid])

box.export_stl("outputs/device_box_apple_tv.stl")
lid.export_stl("outputs/device_box_apple_tv_lid.stl")
