"""This example demonstrates a faceplate with a Jet KVM cutout."""

from gadget_box import FeaturePlate, JetKVM, render_rack_faceplate

plate = render_rack_faceplate(rack_units=1.5, plate=FeaturePlate([[JetKVM()]]))

# Show the plate in the OCP viewer
plate.show()
