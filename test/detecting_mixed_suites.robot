*** Settings ***
Resource    detection_keywords.resource
Test Setup       Create Fixture Data Folder
Test Teardown    Remove Fixture Data Folder


*** Test Cases ***
Test Detect evidence of angular and aspnet in root folder
    Given There is a simple "angular" project in "root/subfolder1" folder
    And There is a simple "aspnet" project in "root/subfolder2" folder
    When The user runs Stack Identification
    Then The folder should have "1" "angular" project
    And The folder should have "1" "aspnet" project
