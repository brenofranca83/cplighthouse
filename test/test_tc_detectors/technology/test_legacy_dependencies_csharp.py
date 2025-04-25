def test_csharp_no_legacy_dependency_should_return_no_tcs(
    empty_folder, csharp_legacy_dependencies_detector
):
    # given
    detector = csharp_legacy_dependencies_detector
    # when
    result = detector.detect_tcs_in_project(empty_folder)
    # then
    assert result is None


def test_project_with_no_legacy_dependencies_should_return_no_tcs(
    simples_asp_net_project_and_metadata,
    csharp_legacy_dependencies_detector,
):
    # given
    project_str, csharp_project_metadata = simples_asp_net_project_and_metadata
    detector = csharp_legacy_dependencies_detector
    # when
    result = detector.detect_tcs_in_project(csharp_project_metadata)
    # then
    assert result is None
