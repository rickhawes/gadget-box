"""Add Network Keystone cutouts to a plate."""

from gadget_box.core import AssetPath

from .import_feature import ImportFeature


class Keystone(ImportFeature):
    """
    Add Network Keystone cutout to a face plate.
    """

    ASSET = "keystone.brep"

    def __init__(self) -> None:
        super().__init__(AssetPath(self.ASSET), cutout=True)
