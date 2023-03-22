*** Settings ***
Resource    detection_keywords.resource
Test Setup       Create Fixture Data Folder
Test Teardown    Remove Fixture Data Folder


*** Test Cases ***
Test Detect evidence of ASP.NET in root folder
    Given There is a simple "ASP.NET" project in "root" folder
    When The User Runs Stack Identification
    Then The Result Should Be "1" "asp_net" project
