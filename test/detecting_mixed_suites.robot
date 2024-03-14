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

Test Detect evidence of 1 angular project in root folder and 2 aspnet in subolder
    Given There is a simple "angular" project in "root" folder
    And There is a simple "aspnet" project in "root/subfolder01" folder
    And There is a simple "aspnet" project in "root/subfolder02" folder
    When The user runs Stack Identification
    Then The folder should have "1" "angular" projects
    And The folder should have "2" "aspnet" projects

Test Detect no evidence of angular in an aspnet root folder
    Given There is a simple "aspnet" project in "root" folder
    When The user runs Stack Identification
    Then The folder should have "0" "angular" project

Test Detect evidence of react and angular in root folder
    Given There is a simple "angular" project in "root/subfolder1" folder
    And There is a simple "react" project in "root/subfolder2" folder
    When The user runs Stack Identification
    Then The folder should have "1" "angular" project
    And The folder should have "1" "react" project

Test Detect evidence of 1 angular project in root folder and 2 react in subolder
    Given There is a simple "angular" project in "root" folder
    And There is a simple "react" project in "root/subfolder01" folder
    And There is a simple "react" project in "root/subfolder02" folder
    When The user runs Stack Identification
    Then The folder should have "1" "angular" projects
    And The folder should have "2" "react" projects

Test Detect no evidence of angular in an react root folder
    Given There is a simple "react" project in "root" folder
    When The user runs Stack Identification
    Then The folder should have "0" "angular" project

Test Detect no evidence of react in an angular root folder
    Given There is a simple "angular" project in "root" folder
    When The user runs Stack Identification
    Then The folder should have "0" "react" project

Test Detect evidence of node and react in root folder
    Given There is a simple "node" project in "root/subfolder1" folder
    And There is a simple "react" project in "root/subfolder2" folder
    When The user runs Stack Identification
    Then The folder should have "1" "node" project
    And The folder should have "1" "react" project

Test Detect evidence of 1 react project in root folder and 2 node in subolder
    Given There is a simple "react" project in "root" folder
    And There is a simple "node" project in "root/subfolder01" folder
    And There is a simple "node" project in "root/subfolder02" folder
    When The user runs Stack Identification
    Then The folder should have "1" "react" projects
    And The folder should have "2" "node" projects

Test Detect no evidence of react in an node root folder
    Given There is a simple "node" project in "root" folder
    When The user runs Stack Identification
    Then The folder should have "0" "react" project

Test Detect no evidence of node in an react root folder
    Given There is a simple "react" project in "root" folder
    When The user runs Stack Identification
    Then The folder should have "0" "node" project
