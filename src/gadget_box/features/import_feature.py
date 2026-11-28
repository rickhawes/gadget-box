"""Import from a file the shape and place on it on a plate."""

from typing import override

from gadget_box.core import Assembler, BoxBlock, Feature, ImportBlock, ResourcePath


class ImportFeature(Feature):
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
                from the enclosing model or place on top of it. Defaults to True.
        """
        self.cutout = cutout
        self.block = ImportBlock(resource)

    @override
    def desired_size(self) -> Feature.DesiredSize:
        return Feature.DesiredSize(self.block.size.to_2d(), False)

    @override
    def render(self, asm: Assembler) -> None:
        if self.cutout:
            # Cutout the plate first
            cutout_asm = asm.make_cutout_sub()
            box = BoxBlock(
                dx=self.block.size.x, dy=self.block.size.y, dz=asm.plate_depth
            )
            cutout_asm.place_block(box)
            # Add the import block in the cutout (explicitly override the cut mode)
            cutout_asm.place_block(self.block, cut=False)
        else:
            # Add the imported block on the plate
            asm.place_block(self.block)
