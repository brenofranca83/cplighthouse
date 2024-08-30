*** Settings ***
Resource            detection_keywords.resource

Test Setup          Create Fixture Data Folder
Test Teardown       Remove Fixture Data Folder


*** Test Cases ***
Test Detect evidence of node in root folder
    Given There is a simple "node" project in "root" folder
    When The user runs Stack Identification
    Then The folder should have "1" "node" project

Test Detect evidence of 1 node project in root folder and 1 in subfolder
    Given There is a simple "node" project in "root" folder
    And There is a simple "node" project in "root/subfolder" folder
    When The user runs Stack Identification
    Then The folder should have "2" "node" projects

Test Detect evidence of 1 node project in root folder and 2 in different subfolders
    Given There is a simple "node" project in "root" folder
    And There is a simple "node" project in "root/subfolder01" folder
    And There is a simple "node" project in "root/subfolder02" folder
    When The user runs Stack Identification
    Then The folder should have "3" "node" projects

Test Detect evidence of 1 node project and 1 react project in a next project
    Given There is a simple "next" project in "root" folder
    And The user runs Stack Identification
    Then The folder should have "1" "node" project
    And The folder should have "1" "react" project
