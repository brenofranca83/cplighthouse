*** Settings ***
Resource    detection_keywords.resource
Test Setup       Create Fixture Data Folder
Test Teardown    Remove Fixture Data Folder


*** Test Cases ***
Test Detect evidence of angular in root folder
    Given There is a simple "angular" project in "root" folder
    When The user runs Stack Identification
    Then The folder should have "1" "angular" project
