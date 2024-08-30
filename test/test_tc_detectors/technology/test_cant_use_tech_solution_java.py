from cplighthouse.core.technical_challenges import Challenge

from .cant_use_tech_solution_fixtures import (
    category_name,
    tc_profile_java_test_project,
    test_project_profile_name,
)


def test_cant_use_tech_solution_detector_with_expected_dependency_should_not_return_tcs(
    tc_150_test_fixture,
):
    # given
    tc_profiles = tc_profile_java_test_project
    existing_project_profile_name = test_project_profile_name
    project_path, project_metadata, expected_report, detector = tc_150_test_fixture(
        tc_profiles, existing_project_profile_name
    )
    # when
    result = detector.detect_tcs_in_project(project_metadata)
    # then
    assert result is None


def test_cant_use_tech_solution_detector_without_expected_dependency_should_return_one_tc(
    tc_150_test_fixture,
):
    # given
    expected_challenge = Challenge.CANT_USE_TECHNICAL_SOLUTION
    tc_profiles = {
        test_project_profile_name: {"java": {category_name: "fake dependency"}}
    }
    existing_project_profile_name = test_project_profile_name
    project_path, project_metadata, _, detector = tc_150_test_fixture(
        tc_profiles, existing_project_profile_name
    )
    # when
    report = detector.detect_tcs_in_project(project_metadata)
    # then
    (challenge_instance,) = report.challenges
    resulting_challenge = challenge_instance.challenge
    assert resulting_challenge == expected_challenge
