"""Show a device box with multiple features and screw fasteners."""

import gadget_box as gb
from gadget_box.core import hole_patterns

# A device box has an interior size, a style and a set of back_features
size = gb.Vec3(140, 100, 31)

style = gb.DeviceBoxStyle(fastener=gb.ScrewLidFastners.M3X5_7)

features: gb.PlateDict = {
    gb.AxDir3.TOP: gb.Plate([[gb.XSpacer(), gb.CornerHolder(93.24, 93.24, 16)]]),
    gb.AxDir3.BOTTOM: gb.Plate([[gb.XSpacer(), gb.CornerHolder(93.24, 93.24, 16)]]),
    gb.AxDir3.BACK: gb.Plate([[gb.CircleCutout(10)]]),
    gb.AxDir3.RIGHT: gb.Plate([[gb.Spacer(more_x=True, hole_pattern=gb.HexFill())]]),
    gb.AxDir3.LEFT: gb.Plate([[gb.Spacer(more_x=True, hole_pattern=gb.HexFill())]]),
}
box, lid = gb.render_device_box(size, features, style)
gb.show_multiple([box, lid])

box.export_step("outputs/device_box_features.step")
lid.export_step("outputs/device_box_features_lid.step")
