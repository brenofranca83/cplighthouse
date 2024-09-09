## v0.11.1 (2024-09-09)

### Refactor

- **tc_ignored_tests**: separated abstract and concrete code

## v0.11.0 (2024-08-30)

### Feat

- **CantUseTechSolutionDetector**: initial version

### Fix

- **test_detect_tcs_command_with_json_output**: avoiding html file leaking from tests
- **ProjectReportContainer**: safe guard the report argument
- **detect_tcs_in_project**: returning None when no tc has been found

### Refactor

- **SimpleTCDetectorPlugin**: plugins with higher abstraction level
- **Dependency**: absent dependency fuzzy logic
- **ChallengeInstance**: adding msg field
- **project_config_yaml**: sample structure
- **tc_profiles_yaml**: sample structure
- **cant_use_tech_solution**: module

## v0.10.0 (2024-08-30)

### Feat

- **cli**: detect-ts html report
- **jinja**: add jinja template for rendering project report list

### Fix

- **jinja**: creating_project_report should receive a list of project reports
- **node_identifier**: now a next dependency must reveal a node project

## v0.9.0 (2024-08-16)

### Feat

- **cli**: plugins command adding TCDetectionProcessPlugin plugins
- **git**: now the tool can perform multiple git clones in parallel
- **cli**: now the user can canceled the operation from identify stack command
- **cli**: now the user can edit the paths where the remote repositories will be downloaded

### Fix

- **robot_get_fixture_options**: projects option
- **test_smoke_identify_stack_command_with_verbose**: decorated_identify_stacks projects argument
- **test_detect_tcs_command_with_json_output**: command option
- **detector**: plugin generator from the plugin factory
- **cli**: import fix
- **cli**: bug in the clone path list
- **test_identify_stack_command_with_url_and_folder**: strip away color code from text to make assert easy
- **repo_url_fixture**: removing race condition

### Refactor

- **cli**: integrate the cli with the new multiple git clones function

## v0.8.0 (2024-08-15)

### Feat

- **cli**: detect-tcs json option

### Fix

- **test_detect_tcs_command_with_json_output**: challenge count
- **detect_technical_challenges**: using project report container
- **TCDetectionMetadataTracker**: using project report container
- **detect_tcs_in_project**: organizing tcs in a set to instantiate a project report

### Refactor

- **cli**: detect-tcs verbose option
- **ProjectReport**: in-place add method
- **ProjectReportContainer**: manage project reports
- **ProjectReport**: adding a hashable id
- **ChallengeInstance**: __dict_factory_override__ to allow jsonify
- **technical_challenges**: enums easy to jsonify
- **dataclasses_override**: converting set to list to support dataclass-json convertion
- **dataclasses_override**: custom asdict to convert dataclasses to json
- **TCDetectionMetadataTracker**: tc detection json
- **TCDetectorPluginFactory**: detect_tcs_in_project fire events to middleware
- **TCDetectionProcessPlugin**: tc_project_detection_ended added project_report
- **java_test_project_with_one_tc_fixture**: return str instead of path
- **cli**: detect_tcs returning ProjectReports

## v0.7.0 (2024-03-14)

### Feat

- **jinja**: implements tooltip in the build descriptor path

### Fix

- **node**: adds typescript in the source extensions
- **jinja-template**: toggle button was buggy when there were multiple projects with the same name
- **node**: command break with wrong indentation
- **node**: dependency list

### Refactor

- **project-metadata-middleware**: adds some defensive programming
- **cli**: now the HTML is not supposed to be rendered when the html-report parameter is not passed
- **node**: changes to the Node.js dependencies list

## v0.6.0 (2024-02-02)

### Feat

- **jinja**: adds a path validation function

### Refactor

- **project-metadata-middleware**: avoids unnecessary processing and prints a message when no projects are found
- **vscode**: remove vscode config file
- **__init__**: removes dead code
- **html_report_path_verification**: tests moved from test_jinja to test_cli
- **html_report_path_verification**: moving from jinja to cli
- **path_verification**: renamed to html_report_path_verification
- **path_verification**: crossplatform checking if file is html
- **stack_identifiers**: isolating resource class from external dependency
- **message_handlers**: decoupling implementation details from resource class
- **jinja**: refactor the path relative to source folder function and adds defensive programming

### Perf

- **project_metadata_middleware**: modularizes functions

## v0.5.1 (2023-12-15)

### Fix

- **poetry.lock**: pip-audit security update on gitpython, mkdocs and cryptography
- **ReactIdentifierPlugin**: prevent AttributeError when package.json is malformed
- **PackageJson**: _get_project_name needs path to be already initialized
- **PackageJson**: __getattr__ returns None instead of raising a dict KeyError
- **ReactIdentifierPlugin**: doesnt raise ReactNotFoundException anymore
- **PackageJson**: handling JSONDecodeError from a malformed json
- exceptions are not swallowed anymore in FilesAndFoldersIdentifierPlugin workflow

### Refactor

- **ReactIdentifierPlugin**: PackageJson method changed to all_dependencies_list attribute
- **npm**: PackageJson now uses fastjsonschema and dynamically load attributes
- **package-json-schema**: JSON schema for NPM package.json files
- **ReactNotFoundException**: updating inheritance
- **workspace**: AngularNotFoundException structure
- **exceptions**: added CPLightHouseException and StackNotFoundException
- **cli**: bringing back the __main__ clause

## v0.5.0 (2023-08-03)

### Feat

- **cli**: identify stack can clone from a remote git repository

### Fix

- **git**: reraising CalledProcessError when not related to repository

### Refactor

- **git**: replacing file existing error for a especific exception
- **git**: git_local_repository fixture replaced by make_git_repo
- **sets_path**: extracting function to get repo name
- **git**: exception handling only in execute git function
- **git**: isolating try and except
- **git**: repo_url will always be a str
- **cli**: identify stack console printing code
- **cli**: making error message explicit in test
- **conftest**: git_local_repository_str fixture is now the make_git_repo builder
- **sets_path**: updated exception message when clone path is not empty

## v0.4.2 (2023-06-15)

### Fix

- **contributing**: documentation to new contributors

## v0.4.1 (2023-06-09)

### Fix

- **GitLabCI**: pages job using current version to publish

## v0.4.0 (2023-06-09)

### Feat

- **cli**: plugins command lists all available plugins

### Refactor

- **SimpleIdentificationProcessPlugin**: methods docstrings
- **IdentifierPluginFactory**: get_plugins renamed to yield_identifier_plugins
- **cli**: removing unecessary if __main__ clause

## v0.3.0 (2023-06-02)

### Feat

- **cplighthouse**: cli command

## v0.2.0 (2023-05-31)

### Fix

- **get_files**: can find exact file names

### Refactor

- **IdentifierPlugin**: get_project_type is now an instance method
- **FilesAndFoldersIdentifierPlugin**: rewriting load_metadata_object type hint
- **AngularIdentifierPlugin**: package json load moved to workspace build system
- **AngularIdentifierPlugin**: moved to angular_identifiers submodule
- **FilesAndFoldersIdentifierPlugin**: load_metadata_object is now a generator
- **ASPNetIdentifierPlugin**: identify project using one method
- **FilesAndFoldersIdentifierPlugin**: path lookup using finders functions
- **get_files**: renamed to get_paths
- **get_files**: moved to core finders submodule
- **get_files**: now implemented by a generator

## v0.1.0 (2023-05-11)

### Feat

- **managers**: plugins are now dynamically loaded
- **cli**: json-output option expects the path to the json file
- **stack-identifier**: extracting version metadata from dependencies for asp_net projects
- **json_output**: parameter for json output in stack identification command
- **cli**: detect ASP.NET projects on CLI
- **stack-identifier**: asp_net_core technology stack identification
- **stack detector**: detect a simple ASP.NET project
- **parsers**: parsing a csharp file
- **c#6 parser**: squashing bugs for c#6 lexer, parser, and listener
- detect dependencies from an ASP.NET config file

### Refactor

- **stack_identifiers**: extracted IdentifierPlugin abstract class
- **asp_net_identifier**: plugin now needs to be instantiated
- **asp_net_identifier**: ASPNetIdentifierPlugin now encapsulates all code
- **asp_net_identifier**: specific identification code moved to a plugin
- **detector**: simplifying csproj and cs source file detection
- **cli**: identify-stacks argument and options with default vars
- **detector**: plugin dispatchers now fire life cycle events
- **stack_identifiers**: renamed methods for TechStackIdentifierMiddleware and its implementations
- **detector**: detector module moved inside core
- **cli**: extracted a stack identifier middleware abstraction
- **cli-and-detector**: improving readability of 3 functions
- **conftest**: fixture to return a string with test project path
- **conftest**: data_folder_fixture now composes other fixtures
- **tests-asp_net**: renaming asp_net tests and fixtures
- **test_asp_net_stack**: rename it to test_detect_csproj_in_a_small_project
- **asp_net_fixtures**: core of test data creation for asp_net is more flexible
- **test-fixture**: renamed csproj test variables
- **cdlighthouse**: the main package now is called cplighthouse, all code was refactored to account for this change
- **identify_stacks**: cli integrated to main stack id function
- **identify_stacks**: it is now plugable with callbacks to allow integration with cli
- **cli**: moving imports from relative to absolute
- **parsers**: remove entire parsers module
- **src**: src module renamed to cdlighthouse
- **robot-spec**: rename assertion keywords of stack identification
- **detection_keywords**: rename function for tech stack types
- **test fixtures**: pytest and robot fixtures use same core
- **detector**: rename function that identifies tech stack
- **detector**: making the asp_net parsing method more readable
- **test-fixtures**: isolate test data generation to enable pytest and robot to share test fixture logic
- **stack detector test**: simplifying three tests
- **parsers**: removing unused test files
- **parsers**: hello.cs moved to test/
- **csharp_parser_experiment**: fixing imports for new module organization
- **csharp/experiment_hello_world**: fixed for new module structure
- **parsers**: module renamed to avoid collision with antlr4
- **parsers**: restructured whole csharp parser under a module
- **parsers**: moved csharp parsing functions to a module
- **main_experiment_2**: timing function to parse .cs files
- **main_experiment_2**: fixing parsing by forcing read-file encoding to utf-8-sig
- **main_experiment_2**: debugging function to parse .cs files collection
- **main_experiment_2**: added a timing decorator to measure parser performance
- **main_experiment_2**: added a function to parse a bunch of .cs files
- **main_experiment_2**: added a function to retrive .cs files
- **.gitignore**: adding pycharm to ignore list
