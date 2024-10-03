import zipfile
from pathlib import Path

from cplighthouse.core.build_systems.gradle import GradleJDKCompat
from cplighthouse.core.version_util import VersionInterval, VersionList
from cplighthouse.plugins.stack_identification.java_identifier import (
    GradleJavaIdentifierPlugin,
    JavaIdentifierPlugin,
)

from .base_fixtures import create_project, make_dependency

maven_file_content = r"""<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>3.1.0</version>
        <relativePath/> <!-- lookup parent from repository -->
    </parent>
    <groupId>com.example</groupId>
    <artifactId>demo</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>demo</name>
    <description>Demo project for Spring Boot</description>
    <properties>
        <java.version>17</java.version>
    </properties>
    <dependencies>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-web</artifactId>
        </dependency>
        <dependency>
            <groupId>org.projectlombok</groupId>
            <artifactId>lombok</artifactId>
            <optional>true</optional>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-test</artifactId>
            <scope>test</scope>
        </dependency>
        <dependency>
            <groupId>junit</groupId>
            <artifactId>junit</artifactId>
            <version>4.12</version>
            <scope>test</scope>
        </dependency>
    </dependencies>

    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
                <configuration>
                    <excludes>
                        <exclude>
                            <groupId>org.projectlombok</groupId>
                            <artifactId>lombok</artifactId>
                        </exclude>
                    </excludes>
                </configuration>
            </plugin>
        </plugins>
    </build>

</project>
    """  # noqa

maven_test_file = r"""
<project>
  <modelVersion>4.0.0</modelVersion>
  <groupId>mygroupid</groupId>
  <artifactId>myartifactid</artifactId>
  <version>0.0-SNAPSHOT</version>
  <properties>
       <maven.compiler.source>1.8</maven.compiler.source>
       <maven.compiler.target>1.8</maven.compiler.target>
  </properties>
  <dependencies>
    <dependency>
      <groupId>junit</groupId>
      <artifactId>junit</artifactId>
      <version>4.12</version>
      <type>jar</type>
    </dependency>
  </dependencies>
</project>
"""

junit4_single_test_case = r"""
package com.junitSamples;

import static org.junit.Assert.assertEquals;
import com.projectA.Calculator;
import org.junit.Test;

public class Junit4SingleCaseTest {

  @Test
  public void evaluatesExpression() {
    Calculator calculator = new Calculator();
    int sum = calculator.evaluate("1+2+3");
    assertEquals(6, sum);
  }

}
"""
junit4_one_case_one_ignored = r"""
package com.junitSamples;

import static org.junit.Assert.assertEquals;
import com.projectA.Calculator;
import org.junit.Test;
import org.junit.Ignore;

public class Junit4OneCaseOneIgnoredAnnotationFirstTest {

  @Test
  public void evaluatesExpression() {
    Calculator calculator = new Calculator();
    int sum = calculator.evaluate("1+2+3");
    assertEquals(6, sum);
  }

  @Ignore
  @Test
  public void brokenTest() {
    Calculator calculator = new Calculator();
    int sum = calculator.evaluate("a+2+3");
    assertEquals(6, sum);
  }
}
"""

gradlew_projects_output = r"""
    > Task :projects

    ------------------------------------------------------------
    Root project 'gradle-project-under-test'
    ------------------------------------------------------------

    Root project 'gradle-project-under-test'
    +--- Project ':subproject-1'
    +--- Project ':subproject-2'
    \--- Project ':subproject-3'

    To see a list of the tasks of a project, run gradlew <project-path>:tasks
    For example, try running gradlew :tasks

    BUILD SUCCESSFUL in 443ms
    1 actionable task: 1 executed
"""

gradle_projects_output_with_capitalized_keywords = r"""
    > Task :projects

    ------------------------------------------------------------
    Root Project 'gradle-project-under-test'
    ------------------------------------------------------------

    Root Project 'gradle-project-under-test'
    No Sub-projects

    To see a list of the tasks of a project, run gradlew <project-path>:tasks
    For example, try running gradlew :tasks

    BUILD SUCCESSFUL in 443ms
    1 actionable task: 1 executed
"""


def get_java_identifier():
    return JavaIdentifierPlugin()


def get_gradle_java_identifier():
    return GradleJavaIdentifierPlugin()


def make_maven_project(folder_path):
    project_files = {
        "pom.xml": maven_file_content,
        "src/main/java/com/example/demo/DemoApplication.java": None,
        "src/test/java/com/example/demo/DemoApplicationTests.java": None,
        "src/main/resources/application.properties": None,
    }
    return create_project(folder_path, project_files)


def make_maven_simple_test_project_with_one_tc(folder_path):
    pom_xml_path = "pom.xml"
    test_folder = Path("src") / "test" / "java" / "com" / "junitSamples"
    test_case_path = test_folder / "Junit4SingleCaseTest.java"
    case_ignored_path = test_folder / "Junit4OneCaseOneIgnoredAnnotationFirstTest.java"
    test_case_str = str(test_case_path)
    case_ignored_str = str(case_ignored_path)
    project_files = {
        pom_xml_path: maven_test_file,
        test_case_str: junit4_single_test_case,
        case_ignored_str: junit4_one_case_one_ignored,
    }
    return create_project(folder_path, project_files)


def make_lombok_dependency():
    return make_dependency("org.projectlombok.lombok")


def make_junit_dependency():
    return make_dependency("junit.junit", "4.12")


def make_gradlew_projects_output():
    return gradlew_projects_output


def make_gradle_projects_output_with_capitalized_keywords():
    return gradle_projects_output_with_capitalized_keywords


def make_gradle_project(base_path: Path, project_name: str):
    extract_path = base_path / "project"
    zip_path = Path(f"test/{project_name}.zip")
    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(extract_path)
    project_path = extract_path / project_name
    project_str = str(project_path)
    return project_str


def make_gradle_jdk_compatibility_descriptor():
    compatibility = GradleJDKCompat(
        gradle_versions=VersionInterval("5.0.0", "5.4.0"),
        jdk_versions=VersionList(["1.8.0", "9.0.0", "10.0.0", "11.0.0"]),
    )
    return compatibility
