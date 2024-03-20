# given
from pathlib import Path
from typing import Generator

import pytest

from cplighthouse.core.abstract_layer import Dependency, ProjectData
from cplighthouse.core.plugins.stack_identifiers import (
    FilesAndFoldersIdentifierPluginImproperlyConfiguredError,
    SimpleFilesAndFoldersIdentifierPlugin,
)


class BuildDescriptorIdentifierPlugin(SimpleFilesAndFoldersIdentifierPlugin):
    NAME = "example"
    VERSION = "1.0.0"
    BUILD_DESCRIPTORS = ["example.txt"]
    SOURCE_EXTENSIONS = ["txt"]

    def load_metadata_object(self, path: Path) -> Generator[ProjectData, None, None]:
        yield ProjectData(
            name="example",
            path=path,
            dependencies=[Dependency(name="junit", version="4.12")],
            source_folders=[path.parent],
        )


class BuildDescriptorExtensionIdentifierPlugin(SimpleFilesAndFoldersIdentifierPlugin):
    NAME = "example"
    VERSION = "1.0.0"
    BUILD_DESCRIPTORS_EXTENSIONS = ["txt"]
    SOURCE_EXTENSIONS = ["txt"]

    def load_metadata_object(self, path: Path) -> Generator[ProjectData, None, None]:
        yield ProjectData(
            name="example",
            path=path,
            dependencies=[Dependency(name="junit", version="4.12")],
            source_folders=[path.parent],
        )


class MisconfiguredIdentifierPlugin(SimpleFilesAndFoldersIdentifierPlugin):
    NAME = "example"
    VERSION = "1.0.0"
    BUILD_DESCRIPTORS = ["example.txt"]
    BUILD_DESCRIPTORS_EXTENSIONS = ["txt"]
    SOURCE_EXTENSIONS = ["txt"]

    def load_metadata_object(self, path: Path) -> Generator[ProjectData, None, None]:
        yield ProjectData(
            name="example",
            path=path,
            dependencies=[Dependency(name="junit", version="4.12")],
            source_folders=[path.parent],
        )


def test_can_instantiate_build_descriptor_identifier_plugin():
    # when
    plugin = BuildDescriptorIdentifierPlugin()
    # then
    assert plugin is not None


def test_can_instantiate_build_descriptor_extension_identifier_plugin():
    # when
    plugin = BuildDescriptorExtensionIdentifierPlugin()
    # then
    assert plugin is not None


def test_dont_mix_build_descriptor_and_extensions_properties():
    with pytest.raises(FilesAndFoldersIdentifierPluginImproperlyConfiguredError):
        MisconfiguredIdentifierPlugin()
