"""Shows a stands feature."""

from gadget_box import FourStands, feature_xray

stands = FourStands(20, 30)
model = feature_xray(stands)

# Show the model in the OCP viewer
model.show()
