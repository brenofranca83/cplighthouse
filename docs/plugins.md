
# Available Plugins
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
