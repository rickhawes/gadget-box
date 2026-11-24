"""This example demonstrates a 10-inch rack faceplate with a 3 network
keystone cutouts."""

from gadget_box import FaceplateStyle, FeaturePlate, Keystone, render_rack_faceplate

# A 1u faceplace with ribs and one row with 3 network keystone cutouts.
plate = render_rack_faceplate(
    rack_units=1.0,
    style=FaceplateStyle(rib=FaceplateStyle.STD_RIB),
    plate=FeaturePlate([[Keystone()] * 3]),
)

# Show the plate in the OCP viewer
plate.show()
