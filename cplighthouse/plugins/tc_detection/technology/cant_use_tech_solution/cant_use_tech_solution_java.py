from pathlib import Path
from typing import List, Union

import yaml

from cplighthouse.core.abstract_layer import (
    ChallengeInstance,
    Dependency,
    ProjectMetadata,
    ProjectReport,
    ProjectType,
    StackDefinition,
)
from cplighthouse.core.plugins.tc_detectors import ProjectLevelTCDetectorPlugin
from cplighthouse.core.technical_challenges import Challenge, Location


class CantUseTechSolutionDetector(ProjectLevelTCDetectorPlugin):
    """Class to detect projects which are not using known technical solutions."""

    def __init__(self):
        super().__init__()
        self.challenge = Challenge.CANT_USE_TECHNICAL_SOLUTION
        current_folder = Path(__file__).parent
        tc_profile_path = current_folder / "tc_profiles.yaml"
        project_config_path = current_folder / "project_config.yaml"
        with open(tc_profile_path, "r", encoding="UTF-8") as tc_profile_file:
            self.tc_profiles = yaml.safe_load(tc_profile_file)
        with open(project_config_path, "r", encoding="UTF-8") as project_config_file:
            self.project_config = yaml.safe_load(project_config_file)

    @property
    def challenges(self) -> List[Challenge]:
        return [self.challenge]

    @property
    def stacks(self):
        project_type = ProjectType(
            name="*",
            version="*",
            source_file_extensions=["*"],
            metadata_file_names=["*"],
        )
        definition = StackDefinition(project_type, [])
        return [definition]

    def detect_tcs_in_project(
        self, project: ProjectMetadata
    ) -> Union[ProjectReport, None]:
        challenges = set()
        project_type = project.project_type
        dependencies = project.project_data.dependencies
        project_path = project.project_data.path
        project_path_str = str(project_path)
        if project_profiles := self.project_config.get(project_path_str):
            for project_profile in project_profiles:
                tc_profile = self.tc_profiles.get(project_profile, {})
                if dependency_categories := tc_profile.get(project_type.name):
                    for category, solution in dependency_categories.items():
                        if Dependency.is_solution_absent_from_dependencies(
                            solution, dependencies
                        ):
                            location = Location(project_path)
                            challenge_instance = ChallengeInstance(
                                self.challenge,
                                location,
                                f'Missing category "{category}" '
                                f'from TC profile "{project_profile}" '
                                f'in a "{project_type.name}" stack',
                            )
                            challenges.add(challenge_instance)
        if challenges:
            return ProjectReport(project, challenges)
        return None
