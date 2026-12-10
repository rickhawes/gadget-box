"""Features for the Apple TV"""

from enum import Enum

from gadget_box.core import AssetPath, SvgFigure, Vec2

from .corner_holder import GeneralCornerHolder


class AppleTVDims(float, Enum):
    """
    Dimensions for a server rack
    """

    WIDTH = 93.24
    """Width of an Apple TV"""
    DEPTH = 93.24
    """Depth of an Apple TV"""
    HEIGHT = 31.0
    """Height of an Apple TV"""
    RADIUS = 16.0
    """Approximate radius of the Apple TV corner"""


class AppleTVHolder(GeneralCornerHolder):
    """A holder for the Apple TV 4k Gen 4."""

    ASSET = "apple_tv_outline.svg"

    def __init__(self):
        figure = SvgFigure(AssetPath(self.ASSET))
        opening_adjust = Vec2(-AppleTVDims.RADIUS, -AppleTVDims.RADIUS)
        style = GeneralCornerHolder.Style(height=10.0)
        super().__init__(shape=figure, opening=opening_adjust, style=style)
