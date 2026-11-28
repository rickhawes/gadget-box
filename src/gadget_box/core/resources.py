"""Helper functions for resources"""

import abc
import contextlib
import importlib.resources
import pathlib
from typing import Generator, override


class ResourcePath(abc.ABC):
    """Hold a path to resource.

    Attributes:
        path: A path to a resource (file or asset).
    """

    @property
    @abc.abstractmethod
    def suffix(self) -> str:
        """The suffix (i.e. type) of the resource."""

    @contextlib.contextmanager
    @abc.abstractmethod
    def use(self) -> Generator[pathlib.Path, None, None]:
        """Use the resource the as a path.

        Example:
            with resource_path.use() as path:
                import_resource(path)
        """


class AssetPath(ResourcePath):
    """A resource in the asset folder"""

    ASSET_FOLDER: str = "gadget_box.assets"
    """The asset folder for this program"""

    asset: str

    def __init__(self, asset: str) -> None:
        """
        Attr:
            asset: Asset name in the asset folder
        """
        self.asset = asset
        _ = pathlib.Path(self.ASSET_FOLDER + "/" + asset)

    @override
    @property
    def suffix(self) -> str:
        return pathlib.Path(self.asset).suffix

    @override
    @contextlib.contextmanager
    def use(self) -> Generator[pathlib.Path, None, None]:
        resource_path = importlib.resources.files(self.ASSET_FOLDER) / self.asset
        with importlib.resources.as_file(resource_path) as asset_path:
            yield asset_path


class FilePath(ResourcePath):
    """A resource in the file system."""

    path: pathlib.Path

    def __init__(self, file: str) -> None:
        """
        Attr:
            file (str): the path of the file on system
        """
        self.path = pathlib.Path(file)
        if not self.path.exists():
            raise ValueError(f"Path does not exist: {self.path}")

    @override
    @property
    def suffix(self) -> str:
        return self.path.suffix

    @override
    @contextlib.contextmanager
    def use(self) -> Generator[pathlib.Path, None, None]:
        yield self.path
