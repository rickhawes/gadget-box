"""Shows a Cutout feature with a rib."""

import gadget_box as gb

cutout = gb.SlotCutout(10.0, 5.0, gb.CutoutStyle(rib=gb.FaceplateStyle.STD_RIB))
model = gb.feature_xray(cutout)

# Show the model in the OCP viewer
model.show()
