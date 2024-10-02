from cplighthouse.core.version_util import VersionInterval, VersionList


def test_version_2_8_2_should_be_in_interval_2_0_0_to_4_3_0():
    # given
    interval = VersionInterval("2.0.0", "4.3.0")
    version = "2.8.2"
    # when
    in_interval = interval.contains(version)
    # then
    assert in_interval


def test_version_1_8_0_should_not_be_in_interval_2_0_0_to_4_3_0():
    # given
    interval = VersionInterval("2.0.0", "4.3.0")
    version = "1.8.0"
    # when
    in_interval = interval.contains(version)
    # then
    assert not in_interval


def test_version_21_4_4_should_be_on_given_version_list():
    # given
    version = "21.4.4"
    version_list = VersionList(["19.0.0", "20.0.0", "21.0.0"])
    # then
    assert version_list.contains(version)


def test_version_1_8_4_should_not_be_on_given_version_list():
    # given
    version = "1.8.5"
    version_list = VersionList(["19.0.0", "20.0.0", "21.0.0"])
    # then
    assert not version_list.contains(version)


def test_version_23_should_be_on_given_version_list():
    # given
    version = "23"
    version_list = VersionList(["21.0.0", "22.0.0", "23.0.0"])
    # then
    assert version_list.contains(version)
