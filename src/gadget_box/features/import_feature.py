"""Import from a file the shape and place on it on a plate."""

from gadget_box.core import (
    Assembler,
    BoxBlock,
    FeatureDesiredSize,
    ImportBlock,
    ResourcePath,
    Vec3
)


class ImportFeature:
    """A Feature formed using a STL or BREP file"""

    ASSET_PATH: str = "gadget_box.assets"

    cutout: bool = True
    block: ImportBlock

    def __init__(
        self,
        resource: ResourcePath,
        cutout: bool = True,
    ) -> None:
        """
        Initialize the ImportPart with the given path or asset name and
        optional parameters.

        Args:
            resource (ResourcePath): The name of the asset or file to import.
            cutout (bool, optional): Whether to cut out the part
                from the enclosing plate or place on top of it. Defaults to True.
        """
        self.cutout = cutout
        self.block = ImportBlock(resource)

    def desired_size(self) -> FeatureDesiredSize:
        """Return of the import."""
        return FeatureDesiredSize(self.block.size.to_2d(), False)

    def render(self, asm: Assembler) -> None:
        """Render the import to the `asm`."""
        if self.cutout:
            # Cutout the plate first
            cutout_asm = asm.make_cutout_sub()
            box = BoxBlock(
                dx=self.block.size.x, dy=self.block.size.y, dz=asm.plate_depth
            )
            cutout_asm.place_block(box)
            # Add the import block in the cutout (explicitly override the cut mode)
            place = Assembler.Place(offset=Vec3(0, 0, -cutout_asm.plate_depth))
            cutout_asm.place_block(self.block, [place], cut=False)
        else:
            # Add the imported block to the top of the plate
            asm.place_block(self.block)
