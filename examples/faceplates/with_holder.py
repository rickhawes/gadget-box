"""This example demonstrates a faceplate with a holder."""

from gadget_box import BoxHolder, FeaturePlate, Vec3, render_rack_faceplate

holder = BoxHolder(device_size=Vec3(210.0, 33.1, 30), style=BoxHolder.BACK_LIP)
plate = render_rack_faceplate(rack_units=1.0, plate=FeaturePlate([[holder]]))

# Show the plate in the OCP viewer
plate.show()
