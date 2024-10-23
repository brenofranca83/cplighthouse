from cplighthouse.core.version_util import (
    VersionInterval,
    VersionList,
    is_valid_version,
    parse_version_string,
)


def test_check_invalid_version_string():
    # given
    version_str = "invalid_version"
    # when
    is_valid = is_valid_version(version_str)
    # then
    assert not is_valid


def test_check_valid_version_string():
    # given
    version_str = "1.8.87"
    # when
    is_valid = is_valid_version(version_str)
    # then
    assert is_valid


def test_check_valid_version_string_without_patch():
    # given
    version_str = "1.8"
    # when
    is_valid = is_valid_version(version_str)
    # then
    assert is_valid


def test_check_valid_version_string_without_patch_and_minor():
    # given
    version_str = "1"
    # when
    is_valid = is_valid_version(version_str)
    # then
    assert is_valid


def test_check_valid_version_pre_release_string():
    # given
    version_str = "1.8.87-alpha.1"
    # when
    is_valid = is_valid_version(version_str)
    # then
    assert is_valid


def test_check_invalid_version_pre_release_string():
    # given
    version_str = "1.8.87-"
    # when
    is_valid = is_valid_version(version_str)
    # then
    assert not is_valid


def test_check_valid_version_string_with_build_metadata():
    # given
    version_str = "1.0.0+21AF26D3----117B344092BD"
    # when
    is_valid = is_valid_version(version_str)
    # then
    assert is_valid


def test_check_invalid_version_string_with_build_metadata():
    # given
    version_str = "1.0.0+"
    # when
    is_valid = is_valid_version(version_str)
    # then
    assert not is_valid


def test_check_valid_version_pre_release_string_with_build_metadata():
    # given
    version_str = "1.0.0-beta+exp.sha.5114f85"
    # when
    is_valid = is_valid_version(version_str)
    # then
    assert is_valid


def test_version_2_8_2_should_be_in_interval_2_0_0_to_4_3_0():
    # given
    interval = VersionInterval("2.0.0", "4.3.0")
    version = parse_version_string("2.8.2")
    # when
    in_interval = interval.contains(version)
    # then
    assert in_interval


def test_version_1_8_0_should_not_be_in_interval_2_0_0_to_4_3_0():
    # given
    interval = VersionInterval("2.0.0", "4.3.0")
    version = parse_version_string("1.8.0")
    # when
    in_interval = interval.contains(version)
    # then
    assert not in_interval


def test_version_21_4_4_should_be_on_given_version_list():
    # given
    version_list = VersionList(["19.0.0", "20.0.0", "21.0.0"])
    version = parse_version_string("21.4.4")
    # then
    assert version_list.contains(version)


def test_version_1_8_4_should_not_be_on_given_version_list():
    # given
    version_list = VersionList(["19.0.0", "20.0.0", "21.0.0"])
    version = parse_version_string("1.8.5")
    # then
    assert not version_list.contains(version)


def test_version_23_should_be_on_given_version_list():
    # given
    version_list = VersionList(["21.0.0", "22.0.0", "23.0.0"])
    version = parse_version_string("23")
    # then
    assert version_list.contains(version)
