from pathlib import Path
from test.base_fixtures import create_project

from cplighthouse.core.abstract_layer import (
    ChallengeInstance,
    Dependency,
    ProjectData,
    ProjectMetadata,
    ProjectReport,
    ProjectType,
)
from cplighthouse.core.technical_challenges import Challenge, Location
from cplighthouse.plugins.tc_detection.technology.cant_use_tech_solution.cant_use_tech_solution_java import (  # noqa
    CantUseTechSolutionDetector,
)

java_group_id, java_artifact_id = "mygroupid", "myartifactid"
project_name = f"{java_group_id}.{java_artifact_id}"
dependency_group_id, dependency_artifact_id, dependency_version = (
    "junit",
    "junit",
    "4.12",
)
dependency_name = f"{dependency_group_id}.{dependency_artifact_id}"
maven_test_file = f"""
<project>
  <modelVersion>4.0.0</modelVersion>
  <groupId>{java_group_id}</groupId>
  <artifactId>{java_artifact_id}</artifactId>
  <version>0.0-SNAPSHOT</version>
  <properties>
       <maven.compiler.source>1.8</maven.compiler.source>
       <maven.compiler.target>1.8</maven.compiler.target>
  </properties>
  <dependencies>
    <dependency>
      <groupId>{dependency_group_id}</groupId>
      <artifactId>{dependency_artifact_id}</artifactId>
      <version>{dependency_version}</version>
      <type>jar</type>
    </dependency>
  </dependencies>
</project>
"""

java_file_descriptor_name, java_file_descriptor_file = "pom.xml", maven_test_file
java_src_folder = "src/main/"
java_test_folder = "src/test/"
java_source_folders = [java_src_folder, java_test_folder]
java_source_files = {
    "src/main/java/com/example/demo/DemoApplication.java": None,
    "src/test/java/com/example/demo/DemoApplicationTests.java": None,
    "src/main/resources/application.properties": None,
}
java_stack_name = "java"
java_extension = "java"
category_name = "test framework"

test_project_profile_name = "test project"
tc_profile_java_test_project = {
    test_project_profile_name: {"java": {category_name: dependency_artifact_id}}
}


def get_project_metadata(folder_path: Path):
    maven_java_project_type = ProjectType(
        name=java_stack_name,
        version="8",
        source_file_extensions=[java_extension],
        metadata_file_names=[java_file_descriptor_name],
    )
    data = {
        "name": project_name,
        "path": folder_path / Path(java_file_descriptor_name),
        "dependencies": [Dependency(dependency_name, dependency_version)],
        "source_folders": [
            folder_path / Path(folder) for folder in java_source_folders
        ],
        "source_files": [folder_path / Path(name) for name in java_source_files],
    }
    maven_java_project_metadata = ProjectMetadata(
        maven_java_project_type, ProjectData.factory(data)
    )
    return maven_java_project_metadata


def get_project_report(folder_path: Path, metadata: ProjectMetadata):
    challenge_set = {
        ChallengeInstance(
            Challenge.CANT_USE_TECHNICAL_SOLUTION,
            Location(folder_path / Path(java_file_descriptor_name)),
        ),
    }
    report = ProjectReport(metadata, challenge_set)
    return report


def cant_use_tech_solution_detector():
    return CantUseTechSolutionDetector()


def patch_cant_use_tech_solution_detector(tc_profiles, project_config):
    detector = cant_use_tech_solution_detector()
    detector.tc_profiles = tc_profiles
    detector.project_config = project_config
    return detector


def make_maven_project(folder_path) -> str:
    project_files = {
        java_file_descriptor_name: maven_test_file,
    } | java_source_files
    project_path = create_project(folder_path, project_files)
    path_str = str(project_path)
    return path_str


def tc_150_test_data_builder(data_folder, tc_profiles, config_profile_name):
    project_path = make_maven_project(data_folder)
    project_metadata = get_project_metadata(data_folder)
    expected_report = get_project_report(data_folder, project_metadata)
    project_config = {str(project_metadata.project_data.path): [config_profile_name]}
    detector = patch_cant_use_tech_solution_detector(tc_profiles, project_config)
    return project_path, project_metadata, expected_report, detector
