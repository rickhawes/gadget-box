"""A holder for the Jet KVM device."""

from gadget_box.core import AssetPath

from .import_feature import ImportFeature


class JetKVM(ImportFeature):
    """
    A Jet KVM cutout on a faceplate.
    """

    ASSET = "jetkvm_trimmed.brep"

    def __init__(self) -> None:
        super().__init__(AssetPath(self.ASSET), cutout=True)
