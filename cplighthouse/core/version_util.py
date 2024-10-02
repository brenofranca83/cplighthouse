from typing import List

from semver import Version

from cplighthouse.core.exceptions import CPLightHouseException


class InvalidDependencyVersionString(CPLightHouseException):
    pass


def is_valid_version(version: str):
    try:
        Version.parse(version, optional_minor_and_patch=True)
        return True
    except ValueError as exc:
        raise InvalidDependencyVersionString(
            f"Error while reading dependency version: {exc}"
        ) from exc


class VersionInterval:
    def __init__(self, min_version: str, max_version: str = None):
        self._min_version = Version.parse(min_version)
        if max_version:
            self._max_version = Version.parse(max_version)
        else:
            self._max_version = None

    def contains(self, searched_version: str):
        searched_version = Version.parse(
            searched_version, optional_minor_and_patch=True
        )
        if self._max_version:
            return self._min_version <= searched_version < self._max_version
        return self._min_version <= searched_version


class VersionList:
    def __init__(self, version_list: List[str]):
        self._version_list = self.get_version_info_list(version_list)

    def get_version_info_list(self, version_list: List[str]):
        new_version_list = []
        for version in version_list:
            new_version_list.append(Version.parse(version))
        return new_version_list

    def contains(self, searched_version: str):
        searched_version = Version.parse(
            searched_version, optional_minor_and_patch=True
        )
        for version in self._version_list:
            if version.is_compatible(searched_version):
                return True
        return False
