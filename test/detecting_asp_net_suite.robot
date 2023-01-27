*** Settings ***
Resource    detection_keywords.resource


*** Test Cases ***
Test Detect evidence of ASP.NET in root folder
    Given There is a "ASP.NET" project in "root" folder
    When The User Runs Stack Detection
    Then The Result Should Be asp_net
