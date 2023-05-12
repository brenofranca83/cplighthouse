*** Settings ***
Library     ../cplighthouse/core/detector.py
Library     asp_net_fixtures.py
Library     base_fixtures.py
Library     robot_fixtures.py
Library     OperatingSystem


*** Keywords ***
There is a simple "${project}" project in "${folder}" folder
    Log    Creating "${project}" "${folder}"
    Set Test Variable    ${project}
    Set Test Variable    ${folder}
    ${test_folder_path}    Create Simple Project In Folder    ${project}    ${folder}
    Set Test Variable    ${test_folder_path}
    Log    "${project}" project created at "${test_folder_path}"

The user runs Stack Identification
    Log    Triggering Stack Detection on folder "${test_folder_path}"
    ${fixture_folder_path}    Get Fixture Data Path
    ${null_context_obj}    Get Null Context
    ${result}    Identify Stacks    ${fixture_folder_path}    ${null_context_obj}
    Log    ${result}
    Set Test Variable    ${result}

The folder should have "${project_amount_str}" "${project_type}" projects
    Log    Checking Result
    ${stack_name_list}    Get List Of Tech Stack Types    ${result}
    ${integer_project_amount}    Convert To Integer    ${project_amount_str}
    Log    ${stack_name_list}
    Log    ${integer_project_amount}
    Log    ${project_type}
    Log    ${result}
    Should Contain X Times    ${stack_name_list}    ${project_type}    ${integer_project_amount}    ignore_case=True

The folder should have "${project_amount_str}" "${project_type}" project
    The folder should have "${project_amount_str}" "${project_type}" projects
