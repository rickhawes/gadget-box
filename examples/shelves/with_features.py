"""A 10-inch rack shelf example with features."""

from gadget_box import (
    CornerHolder,
    FeaturePlate,
    Keystone,
    ShelfStyle,
    Spacer,
    Vec2,
    render_rack_shelf,
)

shelf = render_rack_shelf(
    rack_units=1.0,
    style=ShelfStyle.CLOSE_FACE,
    base_features=FeaturePlate([[CornerHolder(100, 100, 10)]]),
    face_features=FeaturePlate(
        [[Spacer(10, 10, more_x=True), Keystone()]], outset=Vec2(-5, 0)
    ),
)

# Show the shelf in the viewer. Run 'task viewer' before.
shelf.show()

# Export the shelf to a STL file
shelf.export_stl("outputs/shelf_with_features.stl")
