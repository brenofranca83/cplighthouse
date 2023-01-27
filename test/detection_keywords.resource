*** Settings ***
Library     ../src/detector.py
Library     detector_fixture.py


*** Keywords ***
There is a "${project}" project in "${folder}" folder
    Log    Creating "${project}" "${folder}"
    Set Test Variable    ${project}
    Set Test Variable    ${folder}
    Create Project In Folder    ${project}    ${folder}

The User Runs Stack Detection
    Log    Triggering Stack Detection
    ${result}    Detect Stack    ${folder}
    Set Test Variable    ${result}

The Result Should Be ${expected}
    Log    Checking Result
    Should Be Equal    ${result}    ${expected}
