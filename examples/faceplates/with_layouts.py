"""
This example demonstrates a faceplate with a RowLayout containing 3 cutouts.
Each cutout has a different alignment and padding and shift amount.
"""

from gadget_box import (
    CircleCutout,
    CutoutStyle,
    FaceplateStyle,
    FeaturePlate,
    RectangleCutout,
    SlotCutout,
    render_rack_faceplate,
)

# A faceplate in with features a declarative style.
plate = render_rack_faceplate(
    rack_units=1.0,
    plate=FeaturePlate(
        [
            [
                CircleCutout(5.0),
                RectangleCutout(10.0, 5.0),
                SlotCutout(10.0, 5.0, CutoutStyle(rib=FaceplateStyle.STD_RIB)),
            ]
        ]
    ),
)

# Show the plate in the OCP viewer
plate.show()
