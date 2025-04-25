
# Available Plugins
## React
## Java

### Gradle Plugin
#### Extracting Project Dependencies

To collect the project's dependencies, the plugin takes advantage of Gradle's command-line execution, which provides a wide range of relevant project information with minimal overhead. On the plugin's context, it extracts the subprojects detected in a given project and the dependencies present in each of these subprojects. This is achieved by parsing the output of the `projects` and `dependencies` tasks from Gradle.

The strategy for dependency extraction is as follows:

- Collect all subprojects in the given project.
- For each subproject and the root directory of the project, the plugin generates a report of its dependencies.
- These dependencies are accumulated by the plugin and returned at the end of the process as the project's found dependencies.

!!! info
    In projects that do not use Gradle’s multi-project structure, the subproject collection will return an empty list. In such cases, only the dependencies declared in the root directory will be relevant to the process.

Therefore, the plugin relies on a properly configured Gradle distribution for the project, as well as access to a JDK capable of running it. The plugin leverages the Gradle Wrapper, which is expected to be present in the identified project, allowing it to set up a compatible Gradle installation without requiring additional logic from the plugin. Configuring the JDK is slightly more complex and will be further explained in the next section.

#### Determining a Compatible JDK

The plugin's search for the JDK can be divided into three main steps:

1. **Identifying the Gradle Version**:
    The plugin identifies the version of Gradle that will be installed by the wrapper by parsing the distribution URL declared in the `gradle-wrapper.properties` file. With access to the Gradle version, the plugin queries the compatibility matrix (such as the available at [Gradle’s Compatibility Notes](https://docs.gradle.org/current/userguide/compatibility.html#java_runtime)) to obtain a list of Java versions compatible with the project.

2.  **Inspecting Available JDK Installations**:
    Next, the plugin iterates over environment variables that reference a Java installation and follow the convention detailed below. For each environment variable, the plugin runs the `java -version` command, parses the returned version, and stores the installation’s version and path in a dictionary in the format `{version, executable_path}`.

3.  **Matching Compatible JDK Versions**:
    Finally, the available Java installations on the user's system are compared against the compatible Java versions obtained in step 1. The plugin captures a compatible version of Java and adds it to the `PATH`, which will then be used to run the Gradle Wrapper. In the search for compatible JDKs, the plugin prioritizes the installation referenced by `JAVA_HOME` on the user's system, followed by the most recent Java versions.

!!!info "Java environment variables convention"
    The plugin uses an internal convention where the environment variables pointing to Java installations follow the form `JAVA_HOME_index`, where `index` is an incrementing integer, not necessarily related to the version of the Java installation it references. However, if the user does not configure environment variables according to this implementation, the plugin will still check the version of Java present in `JAVA_HOME`, a common convention across many systems, allowing for a functional but more limited execution.

After a compatible JDK has been defined, the plugin attempts to extract the project's dependencies and subprojects. If the Gradle tasks fail, the plugin will repeat step 3 for the remaining compatible JDK versions that have not yet been tested. This process will continue until the Gradle tasks execute successfully or until all compatible JDK versions have been exhausted (returning an error at the end). This approach was adopted with Gradle projects in mind that, due to internal configurations, have a more restrictive compatibility window for JDKs, which may only be a subset of the JDKs allowed by the Gradle version in use.


#### Handling Error Messages

- **UnableToReadGradleVersionFromProperties**:
    This error indicates that the plugin was able to locate the `gradle-wrapper.properties` file in the project, but either the distribution URL is declared with Gradle version missing, or no distribution URL is present. As a result, the plugin could not determine the compatible Gradle version for the project. Ensure that the distribution URL is correctly specified and is preceded by the keyword "distributionUrl."

- **InvalidVersionString**:
    This error indicates that the plugin successfully parsed the version declared in the Gradle distribution URL in the `gradle-wrapper.properties` file, but the detected version is invalid and does not follow semantic versioning. Ensure that the version formatting is correct.

- **GradlePropertiesFileNotFound**:
    This error indicates that the plugin was unable to locate the `gradle-wrapper.properties` file in the project, preventing it from determining the Gradle version required for execution. Please check if the `gradle-wrapper.properties` file is present in your project structure and is correctly placed as outlined in [Gradle Wrapper documentation](https://docs.gradle.org/current/userguide/gradle_wrapper.html#sec:adding_wrapper).

- **NoGradleVersionFoundInProperties**:
    This error indicates that the `gradle-wrapper.properties` file was located, but no distribution URL is declared. Therefore, the plugin could not determine the compatible Gradle version for the project. Check that the distribution declaration is present and prefixed by the keyword "distributionUrl."

- **UnableToReadProjectNameFromProjectTaskOutput**:
    This error indicates that the plugin executed the project's `properties` task but could not locate the project name in the output string. Ensure that the task’s output is correctly formatted and that the project name is prefixed by "Root project."

- **UnableToParseJavaVersionFromOutputString**:
    This error indicates that for a particular Java installation, the plugin was able to execute the `java -version` command but could not correctly parse the Java version. Verify the output of the command and ensure that the Java version is explicitly displayed.

- **CompatibleJdkNotFound**:
    This error indicates that for the Gradle version used in the project, no compatible JDK version was found on the local system. Ensure that you have a compatible version of Java installed, and that it is correctly referenced by an environment variable following the [earlier conventions](http://127.0.0.1:8000/plugins/#determining-a-compatible-jdk).

- **UnsupportedGradleVersion**:
    This error indicates that the submitted project uses a version of Gradle that is not supported by the plugin. The plugin is only compatible with Gradle versions greater than 2 and less than 9.

- **FailedToExecuteGradle**:
    This is a more general exception, signaling that the plugin was unable to successfully build the project, preventing it from capturing its dependencies. The reasons for this error can vary depending on the particular context. It could stem from the plugin not having access to a compatible JDK version for the project, or from missing configurations within the project that block the build process, for example. To troubleshoot, check the warning messages in the program's execution log, carefully reviewing the build error message for each attempt to run the Gradle tasks with different JDKs.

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
