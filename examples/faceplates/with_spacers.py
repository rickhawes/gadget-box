"""Show a faceplate with a hole pattern for one side."""

import gadget_box as gb

plate = gb.render_rack_faceplate(
    rack_units=1.0,
    plate=gb.FeaturePlate(
        [
            [
                gb.XSpacer(),
                gb.Spacer(more_x=True, hole_pattern=gb.HexFill()),
            ]
        ]
    ),
)

# Show the plate in the OCP viewer
plate.show()
