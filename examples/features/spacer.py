"""Demo a spacer with holes."""

import gadget_box as gb

spacer = gb.Spacer(more_x=True, fill=gb.HexFill())
model = gb.feature_xray(spacer)

# Show the model in the OCP viewer
model.show()
