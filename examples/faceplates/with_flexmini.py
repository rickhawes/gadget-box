"""This example demonstrates a faceplate with a holder."""

import gadget_box as gb

holder = gb.BoxHolder(device_size=gb.Vec3(117.2, 21.3, 90), device_rounding=5, style=gb.BoxHolder.FRONT_LIP)
jetkvm = gb.JetKVM()
cutout = gb.RectangleCutout(20, 30, 3)
plate = gb.render_rack_faceplate(rack_units=1.0, plate=gb.FeaturePlate([[jetkvm, cutout, holder]]))

# Show the plate in the OCP viewer
plate.show()

plate.export_stl("outputs/flex_mini.stl")
