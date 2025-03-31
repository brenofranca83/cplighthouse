*** Settings ***
Resource            detection_keywords.resource

Test Setup          Create Fixture Data Folder
Test Teardown       Remove Fixture Data Folder


*** Test Cases ***
Test Detect evidence of python in root folder
    Given There is a simple "python" project in "root" folder
    When The user runs Stack Identification
    Then The folder should have "1" "python" project

Test Detect evidence of 1 python project in root folder and 1 in subfolder
    Given There is a simple "python" project in "root" folder
    And There is a simple "python" project in "root/subfolder" folder
    When The user runs Stack Identification
    Then The folder should have "2" "python" projects

Test Detect evidence of 1 python project in root folder and 2 in different subfolders
    Given There is a simple "python" project in "root" folder
    And There is a simple "python" project in "root/subfolder01" folder
    And There is a simple "python" project in "root/subfolder02" folder
    When The user runs Stack Identification
    Then The folder should have "3" "python" projects

Test Detect evidence of 1 python project and 1 node project in a next project
    Given There is a simple "python" project in "root" folder
    And There is a simple "node" project in "root" folder
    And The user runs Stack Identification
    Then The folder should have "1" "python" project
    And The folder should have "1" "node" project
