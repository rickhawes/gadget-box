"""Minimal example of a faceplate with a circle cutout feature"""

from gadget_box import (
    CircleFigure,
    Cutout,
    FaceplateStyle,
    FeaturePlate,
    render_rack_faceplate,
)

cutout = Cutout(CircleFigure(10.0), rib=FaceplateStyle.STD_RIB)
plate = render_rack_faceplate(rack_units=1.0, plate=FeaturePlate([[cutout, cutout]]))

plate.show()
