import logging
from dataclasses import dataclass
from pathlib import Path
from subprocess import CalledProcessError
from typing import List, OrderedDict

from cplighthouse.core.exceptions import CPLightHouseException
from cplighthouse.core.parsers.gradle_cmd import (
    GradlewRunner,
    extract_project_and_subprojects_names,
    get_gradle_version,
    get_project_dependencies,
)
from cplighthouse.core.parsers.java_cmd import (
    config_java_env,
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


class FailedToExecuteGradle(CPLightHouseException):
    pass


logger = logging.getLogger(__name__)


@dataclass
class GradleJDKCompat:
    gradle_versions: VersionInterval
    jdk_versions: VersionInterval

    @staticmethod
    def sort_jdks_by_version(available_jdks: OrderedDict):
        java_home_value = available_jdks.popitem(last=False)
        sorted_jdks = OrderedDict((sorted(available_jdks.items())))
        sorted_jdks.update([java_home_value])
        sorted_jdks.move_to_end(java_home_value[0], last=False)
        return sorted_jdks

    def compatible_jdk_exists(self, available_jdks: OrderedDict):
        return any(self.jdk_versions.contains(version) for version in available_jdks)

    def extract_compatible_jdk(self):
        available_jdks = search_available_jdk_versions()
        available_jdks = GradleJDKCompat.sort_jdks_by_version(available_jdks)
        yield from self.get_compatible_jdk(available_jdks)

    def get_compatible_jdk(self, available_jdks: OrderedDict):
        if self.compatible_jdk_exists(available_jdks):
            for version, java_home in available_jdks.items():
                if self.jdk_versions.contains(version):
                    yield version, java_home
        else:
            raise CompatibleJdkNotFound(
                "No compatible JDK was found."
                f"This project should be executed within a jdk in range {self.jdk_versions}"
                "Make sure you have some referenced by a environment variable"
            )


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

        gradle_version = get_gradle_version(path)
        compatibility_descriptor = CompatibilityMatrix.get_compatible_gradle_interval(
            gradle_version
        )
        project_name, dependencies = self.get_project_metadata(
            path, compatibility_descriptor
        )

        super().__init__(
            name=project_name,
            path=path,
            dependencies=dependencies,
            source_folders=source_folders,
        )

    def get_project_metadata(self, path, compatibility_descriptor):
        for gradlew_runner in self.make_gradlew_runner(path, compatibility_descriptor):
            try:
                project_name, subprojects = extract_project_and_subprojects_names(
                    gradlew_runner
                )
                dependencies = get_project_dependencies(subprojects, gradlew_runner)
                return project_name, dependencies
            except CalledProcessError as exc:
                warning_message = (
                    "Exception raised while executing Gradle with Java %s",
                    "With message: %s",
                )
                logger.warning(warning_message, gradlew_runner.runtime_jdk, exc.stderr)
        raise FailedToExecuteGradle(
            "Unable to execute Gradle tasks, check warning logs for more information."
        )

    def make_gradlew_runner(self, path, compatibility_descriptor):
        for _, java_home in compatibility_descriptor.extract_compatible_jdk():
            java_env = config_java_env(java_home)
            gradlew_runner = GradlewRunner(java_env=java_env, project_path=path)
            yield gradlew_runner
