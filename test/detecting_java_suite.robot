*** Settings ***
Resource            detection_keywords.resource

Test Setup          Create Fixture Data Folder
Test Teardown       Remove Fixture Data Folder


*** Test Cases ***
Test Detect evidence of java in root folder
    Given There is a simple "gradle" project in "root" folder
    When The user runs Stack Identification
    Then The folder should have "1" "java" project

Test Detect evidence of 1 gradle project in root folder and 1 in subfolder
    Given There is a simple "gradle" project in "root" folder
    And There is a simple "gradle" project in "root/subfolder" folder
    When The user runs Stack Identification
    Then The folder should have "2" "java" projects

Test Detect evidence of 1 gradle project in root folder and 2 in different subfolders
    Given There is a simple "gradle" project in "root" folder
    And There is a simple "gradle" project in "root/subfolder01" folder
    And There is a simple "gradle" project in "root/subfolder02" folder
    When The user runs Stack Identification
    Then The folder should have "3" "java" projects
