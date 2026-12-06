"""Minimal example of a faceplate with a circle cutout feature"""

from gadget_box import (
    CircleCutout,
    CutoutStyle,
    FeaturePlate,
    Rib,
    render_rack_faceplate,
)

cutout = CircleCutout(10.0, CutoutStyle(rib=Rib.STD))
plate = render_rack_faceplate(rack_units=1.0, plate=FeaturePlate([[cutout, cutout]]))

plate.show()
