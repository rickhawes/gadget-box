"""This example demonstrates a basic shelf with default settings."""

from gadget_box import render_rack_shelf

shelf = render_rack_shelf(rack_units=1.0)

# Show the shelf in the viewer. Run 'task viewer' before.
shelf.show()
