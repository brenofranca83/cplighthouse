import os
import re
from typing import OrderedDict

from semver import Version

from cplighthouse.core.exceptions import CPLightHouseException
from cplighthouse.core.parsers.base_cmd import run_sub_process
from cplighthouse.core.version_util import parse_version_string


class JavaEnvironmentError(CPLightHouseException):
    pass


class UnsetJavaHome(JavaEnvironmentError):
    pass


class UnableToParseJavaVersionFromOutputString(CPLightHouseException):
    pass


def execute_java_version(java_home) -> Version:
    modified_path = config_java_env(java_home)
    command = ["java", "-version"]
    return run_sub_process(command, env=modified_path)


def get_java_version(java_version_output: str) -> str:
    match = re.search(
        r'(?:\s+|")(\d+(\.\d+){0,2})(?:.*\s+|.*")',
        java_version_output,
    )
    if match:
        version = match.group(1)
        return parse_version_string(version)
    raise UnableToParseJavaVersionFromOutputString(
        f"no java version was found in string: {java_version_output}"
    )


def extract_java_version(java_home):
    java_version_output = execute_java_version(java_home)
    java_version = get_java_version(java_version_output)
    return java_version


def search_available_jdk_versions() -> dict:
    java_home_exist = True
    available_jdks = OrderedDict()
    i = 0
    while java_home_exist:
        try:
            java_home = get_java_home(i)
            java_version = extract_java_version(java_home)
            available_jdks.update({java_version: java_home})
            i += 1
        except UnsetJavaHome:
            java_home_exist = False
    return available_jdks


def get_java_home(index: int) -> str:
    if index == 0:
        java_home_var = "JAVA_HOME"
    else:
        java_home_var = f"JAVA_HOME_{index}"

    java_home = os.environ.get(java_home_var)
    if java_home:
        return java_home
    raise UnsetJavaHome(f"Environment variable {java_home_var} is not set.")


def config_java_env(java_home: str):
    modified_env = os.environ.copy()
    modified_env["PATH"] = (
        os.path.join(java_home, "bin") + os.pathsep + modified_env["PATH"]
    )
    modified_env["JAVA_HOME"] = java_home
    return modified_env
