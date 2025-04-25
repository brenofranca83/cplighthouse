
# Available Plugins
## Python
## React
## Java
## ASPNet
## Angular
## Node


**Note:** Our plugin has opted for **Approach 3**. Although it may not cover all projects that do not use these frameworks, we consider it an acceptable initial tradeoff, focusing on systems commonly found in enterprises.

### Approach 1
**Identification through the module system (CommonJS and ESM)**

Node.js has native support for two module systems: CommonJS and ESM. Approach 1 is based on distinguishing between these systems. CommonJS is generally associated with servers, while ESM is compatible with both Node servers and browsers.

**Observations:**

- Node.js establishes rules in the `package.json` file to determine whether a module uses CommonJS or ESM.

**Advantage:**

- If the project uses CommonJS, it is identified as a server application, indicating it is a Node.js project.

**Disadvantages:**

  - Uncertainty when identifying projects using ESM, as it's unclear whether they are web or server applications.

  - Conversion tools may break the distinction between CommonJS and ESM.

  - CommonJS is older, and the trend is towards increasing adoption of ESM.

**Research Findings:**

- There are tools that enable the execution of CommonJS code in browsers.

- Detecting whether a project uses ESM may involve searching for global variables, but this approach is fallible.

### Approach 2
**Use of the optional "engines" field in `package.json`**

Approach 2 considers the optional "engines" field in the `package.json` file. If used, this is a quick way to identify if a project is Node.js.

**Advantages:**

- Quick solution for detection.

**Disadvantages:**

- Depends on the inclusion of the "engines" field in `package.json`.

- If Node.js is not mentioned in this field, we cannot assert that it is not a Node.js project.

- The "engines" field was originally intended to indicate compatibility with specific versions of package managers or the Node engine.

### Approach 3
**Detection of specific Node.js libraries**

Approach 3 focuses on detecting the use of Node.js libraries, frameworks, and APIs.

**Advantages:**

- Quick solution for detection.

- If a project uses Node.js libraries, frameworks, and APIs, the likelihood of it being a Node.js project is high.

**Disadvantages:**

- It is not an absolute truth that the use of Node tools means it is a Node project.

- Technically impossible to achieve 100% detection coverage due to the large and growing number of Node.js tools.


## Python

The current implementation of the Python identification plugin targets Python projects that include a description file in TOML format, as the collection of dependencies and other project metadata relies entirely on the analysis of this file.

#### Parsing the TOML file

TOML is a configuration file format widely used in Python projects to store project metadata and define settings for external tools. Its structure is straightforward and tends to be consistent across projects. However, there are conventions regarding how developers and tools should organize data within a TOML file, which a data parser needs to take into account. This plugin is compatible with the conventions defined in PEP 621 as well as those adopted by the Poetry dependency manager.

Any invalid TOML files, or those that are not compatible with the plugin (for example, compatible with other stacks), are ignored during the parsing process.

The result of the parsing is returned through a `BuildInfoProvider`, which contains information about dependencies (both optional and required), as well as the project's name and path.

!!!info "Invalid Toml File"
    If the plugin encounters an invalid TOML format, it will simply skip metadata extraction for that file, and the stack identification process will continue idependently (without raising any error). Therefore, if the plugin is not recognizing your Python project despite the presence of a TOML file, make sure the file is properly formatted and follows the conventions mentioned above.

#### Identifying a Python Project

Once the project metadata is collected, determining whether it belongs to a Python project is the simplest step. The plugin first checks if the TOML file includes the line `requires-python = "#version"` (which applies to projects following PEP 621). If that line is not found, it then checks whether Python is listed as a dependency in the project (which covers projects using the Poetry format).

#### Handling Error Messages

- **InvalidTomlException**: indicates that the project's TOML file is bad formatted, preventing the plugin from successfully reading it. This error does not mean the file follows a different convention, but rather that it does not conform to the correct TOML format standards.

- **UnsupportedTomlFormat**: indicates that the TOML file is likely valid, but the plugin is unable to extract its metadata. This may happen if the plugin encounters a TOML file from another language (such as Rust's Cargo.toml), or a Python TOML file that follows a convention not supported by the plugin.
