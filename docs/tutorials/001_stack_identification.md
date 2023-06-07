{%set example_folder = "simple_files_and_folders_identifier_plugin/" %}
{%set tutorial_name = "tutorial_001.py" %}
{%set tutorial_file = example_folder + tutorial_name %}
{%set pom_xml_name = "pom.xml" %}
{%set pom_xml = example_folder + pom_xml_name %}
## A simple identifier plugin

Many different technology stacks can be identified by looking at the files and folders of a repository. For example, a Java stack can be identified by looking at the `pom.xml` file, and a Python stack can be identified by looking at the `requirements.txt` or `pyproject.toml` files. We call these files metadata files.

### Metadata files
Metadata files contain information about the stack, such as the name of the stack, the version of the stack, and the dependencies of the stack. In the following example, the `{{ pom_xml_name }}` file contains the name of the stack, the version of the stack, and the dependencies of the stack. You can tell that the stack is a Java stack because the `{{ pom_xml_name }}` file contains the `java.version` tag, its fully qualified name by combining tags `groupId` and `artifactId` is `com.example.demo`, and that it depends on `junit` version `4.12`.

```Xml linenums="1" title="{{ pom_xml_name }}" hl_lines="11-14 24-29"
{! {{ pom_xml }} !}
```

### Project folder structure
Projects can have different folder organization schemes. Java projects can have different folder organization schemes, but an example of a common folder organization scheme is the one often used with Maven:
```Text
java_folder/demo
├── src
│   ├── main
│   │   ├── java
│   │   │   └── com
│   │   │       └── example
│   │   │           └── demo
│   │   │               └── DemoApplication.java
│   │   └── resources
│   │       └── application.properties
│   └── test
│       └── java
│           └── com
│               └── example
│                   └── demo
│                       └── DemoApplicationTests.java
├── pom.xml
└── README.md
```

An example of Python project folder organization scheme:

```Text
python_folder/demo
├── demo
│   ├── __init__.py
│   └── demo.py
├── tests
│   ├── __init__.py
│   └── test_demo.py
├── pyproject.toml
└── README.md
```

### Stack identification strategies
The strategy you will use to identify a specific technology stack depends on the technology stack you are trying to identify. For example, to identify a Java stack that uses Maven, you can look for the `pom.xml` file, and to identify a Python stack, you can look for the `pyproject.toml` file. You can also look for the `requirements.txt` file, but that file is not mandatory, so you might miss some Python stacks. A strategy where you look for the `pom.xml` file will miss some Java stacks that do not use Maven. For example, a Java stack that uses Gradle will not have a `pom.xml` file.

{{ repo.short_name }} architecture provides a way to combine different strategies to identify many stacks through plugins. For example, its possible to implement a plugin that identifies a Java stack by looking for the `pom.xml` file, and another plugin that identifies a Java stack by looking for the `build.gradle` file. The first plugin will identify Java stacks that use Maven, and the second plugin will identify Java stacks that use Gradle. This helps you identify more stacks by implementing small plugins.

To implement a simple plugin that identifies a stack by looking at the files and folders of a repository you have to inherit from `SimpleFilesAndFoldersIdentifierPlugin` and implement two methods: `get_metadata_file_names` and `get_folder_names`. The `get_metadata_file_names` method returns a list of metadata file names, and the `get_folder_names` method returns a list of folder names. The `get_metadata_file_names` method is used to identify the metadata files, and the `get_folder_names` method is used to identify the folder structure of the project.
```Python linenums="1" title="{{ tutorial_name }}"
{! {{ tutorial_file }} !}
```
