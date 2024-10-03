from dataclasses import dataclass
from pathlib import Path
from typing import List

from cplighthouse.core.exceptions import CPLightHouseException
from cplighthouse.core.parsers.gradle_cmd import (
    GradlewRunner,
    extract_project_and_subprojects_names,
    get_gradle_version,
    get_project_dependencies,
)
from cplighthouse.core.parsers.java_cmd import (
    append_java_to_path,
    search_available_jdk_versions,
)
from cplighthouse.core.plugins.stack_identifiers import ProjectDataBuildProvider
from cplighthouse.core.version_util import VersionInterval, VersionList


class GradleCompatibilityError(CPLightHouseException):
    pass


class UnsuportedGradleVersion(GradleCompatibilityError):
    pass


class CompatibleJdkNotFound(GradleCompatibilityError):
    pass


@dataclass
class GradleJDKCompat:
    gradle_versions: VersionInterval
    jdk_versions: VersionInterval

    def extract_compatible_jdk(self):
        available_jdks = search_available_jdk_versions()
        version, java_home = self.get_compatible_jdk(available_jdks)
        return version, java_home

    def get_compatible_jdk(self, available_jdks: dict):
        for version, java_home in available_jdks.items():
            if self.jdk_versions.contains(version) and java_home:
                return version, java_home
        raise CompatibleJdkNotFound


class CompatibilityMatrix:
    compatibility_matrix = [
        GradleJDKCompat(
            gradle_versions=VersionInterval("2.0.0", "4.3.0"),
            jdk_versions=VersionList(["1.8.0"]),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("4.3.0", "4.7.0"),
            jdk_versions=VersionList(["1.8.0", "9.0.0"]),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("4.7.0", "5.0.0"),
            jdk_versions=VersionList(["1.8.0", "9.0.0", "10.0.0"]),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("5.0.0", "5.4.0"),
            jdk_versions=VersionList(["1.8.0", "9.0.0", "10.0.0", "11.0.0"]),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("5.4.0", "6.0.0"),
            jdk_versions=VersionList(["1.8.0", "9.0.0", "10.0.0", "11.0.0", "12.0.0"]),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("6.0.0", "6.3.0"),
            jdk_versions=VersionList(
                ["1.8.0", "9.0.0", "10.0.0", "11.0.0", "12.0.0", "13.0.0"]
            ),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("6.3.0", "6.7.0"),
            jdk_versions=VersionList(
                ["1.8.0", "9.0.0", "10.0.0", "11.0.0", "12.0.0", "13.0.0", "14.0.0"]
            ),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("6.7.0", "7.0.0"),
            jdk_versions=VersionList(
                [
                    "1.8.0",
                    "9.0.0",
                    "10.0.0",
                    "11.0.0",
                    "12.0.0",
                    "13.0.0",
                    "14.0.0",
                    "15.0.0",
                ]
            ),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("7.0.0", "7.3.0"),
            jdk_versions=VersionList(
                [
                    "1.8.0",
                    "9.0.0",
                    "10.0.0",
                    "11.0.0",
                    "12.0.0",
                    "13.0.0",
                    "14.0.0",
                    "15.0.0",
                    "16.0.0",
                ]
            ),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("7.3.0", "7.5.0"),
            jdk_versions=VersionList(
                [
                    "1.8.0",
                    "9.0.0",
                    "10.0.0",
                    "11.0.0",
                    "12.0.0",
                    "13.0.0",
                    "14.0.0",
                    "15.0.0",
                    "16.0.0",
                    "17.0.0",
                ]
            ),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("7.5.0", "7.6.0"),
            jdk_versions=VersionList(
                [
                    "1.8.0",
                    "9.0.0",
                    "10.0.0",
                    "11.0.0",
                    "12.0.0",
                    "13.0.0",
                    "14.0.0",
                    "15.0.0",
                    "16.0.0",
                    "17.0.0",
                    "18.0.0",
                ]
            ),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("7.6.0", "8.1.0"),
            jdk_versions=VersionList(
                [
                    "1.8.0",
                    "9.0.0",
                    "10.0.0",
                    "11.0.0",
                    "12.0.0",
                    "13.0.0",
                    "14.0.0",
                    "15.0.0",
                    "16.0.0",
                    "17.0.0",
                    "18.0.0",
                    "19.0.0",
                ]
            ),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("8.1.0", "8.4.0"),
            jdk_versions=VersionList(
                [
                    "1.8.0",
                    "9.0.0",
                    "10.0.0",
                    "11.0.0",
                    "12.0.0",
                    "13.0.0",
                    "14.0.0",
                    "15.0.0",
                    "16.0.0",
                    "17.0.0",
                    "18.0.0",
                    "19.0.0",
                    "20.0.0",
                ]
            ),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("8.4.0", "8.10.0"),
            jdk_versions=VersionList(
                [
                    "1.8.0",
                    "9.0.0",
                    "10.0.0",
                    "11.0.0",
                    "12.0.0",
                    "13.0.0",
                    "14.0.0",
                    "15.0.0",
                    "16.0.0",
                    "17.0.0",
                    "18.0.0",
                    "19.0.0",
                    "20.0.0",
                    "21.0.0",
                ]
            ),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("8.10.0", "9.0.0"),
            jdk_versions=VersionList(
                [
                    "1.8.0",
                    "9.0.0",
                    "10.0.0",
                    "11.0.0",
                    "12.0.0",
                    "13.0.0",
                    "14.0.0",
                    "15.0.0",
                    "16.0.0",
                    "17.0.0",
                    "18.0.0",
                    "19.0.0",
                    "20.0.0",
                    "21.0.0",
                    "22.0.0",
                ]
            ),
        ),
        GradleJDKCompat(
            gradle_versions=VersionInterval("9.0.0"),
            jdk_versions=VersionList(
                ["17.0.0", "18.0.0", "19.0.0", "20.0.0", "21.0.0", "22.0.0", "23.0.0"]
            ),
        ),
    ]

    @staticmethod
    def get_compatible_gradle_interval(gradle_version: str) -> GradleJDKCompat:
        for version_interval in CompatibilityMatrix.compatibility_matrix:
            if version_interval.gradle_versions.contains(gradle_version):
                return version_interval
        raise UnsuportedGradleVersion(f"Unsuported Gradle version: {gradle_version}")


class Gradle(ProjectDataBuildProvider):
    def __init__(self, path: Path, source_folders: List[Path]):
        root_path = self.get_project_root(path)
        gradlew_runner = self.make_gradlew_runner(root_path)
        project_name, subprojects = extract_project_and_subprojects_names(
            gradlew_runner
        )
        dependencies = get_project_dependencies(subprojects, gradlew_runner)
        super().__init__(
            name=project_name,
            path=root_path,
            dependencies=dependencies,
            source_folders=source_folders,
        )

    def get_project_root(self, path):
        return path.parents[
            2
        ]  # find root path by navigating up from gradle-wrapper.jar

    def make_gradlew_runner(self, root_path):
        gradle_version = get_gradle_version(root_path)
        compatibility_descriptor = CompatibilityMatrix.get_compatible_gradle_interval(
            gradle_version
        )
        _, java_home = compatibility_descriptor.extract_compatible_jdk()
        modified_path = append_java_to_path(java_home)
        gradlew_runner = GradlewRunner(
            java_env={"PATH": modified_path}, project_path=root_path
        )
        return gradlew_runner
