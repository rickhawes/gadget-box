"""Show a device box with multiple features and screw fasteners."""

import gadget_box as gb

# A device box has an interior size, a style and a set of back_features
size = gb.Vec3(140, 100, 31)

style = gb.DeviceBoxStyle(fastener=gb.ScrewLidFastners.M3X5_7)

features = gb.PlateDict(
    {
        gb.AxDir3.RIGHT: gb.FeaturePlate(
            [[gb.Spacer(more_x=True, hole_pattern=gb.HexFill())]]
        ),
        gb.AxDir3.LEFT: gb.FeaturePlate(
            [[gb.Spacer(more_x=True, hole_pattern=gb.HexFill())]]
        ),
        gb.AxDir3.TOP: gb.FeaturePlate(
            [[gb.XSpacer(), gb.CornerHolder(93.24, 93.24, 16)]]
        ),
        gb.AxDir3.BOTTOM: gb.FeaturePlate(
            [[gb.XSpacer(), gb.CornerHolder(93.24, 93.24, 16)]]
        ),
    }
)
box, lid = gb.render_device_box(size, features, style)
gb.show_multiple([box, lid])
