{%set example_folder = "simple_files_and_folders_identifier_plugin/" %}
{%set tutorial_name = "tutorial_001.py" %}
{%set tutorial_file = example_folder + tutorial_name %}
{%set pom_xml_name = "pom.xml" %}
{%set pom_xml = example_folder + pom_xml_name %}
{%set plugin_abstract_class = "[IdentifierPlugin][cplighthouse.core.plugins.stack_identifiers.IdentifierPlugin]" %}
{%set simple_plugin_abstract_class = "[SimpleFilesAndFoldersIdentifierPlugin][cplighthouse.core.plugins.stack_identifiers.SimpleFilesAndFoldersIdentifierPlugin]" %}
{%set load_metadata_method = "[load_metadata_object][cplighthouse.core.plugins.stack_identifiers.FilesAndFoldersIdentifierPlugin.load_metadata_object]" %}
{%set dependency_class = "[Dependency][cplighthouse.core.abstract_layer.Dependency]" %}
{%set project_data_class = "[ProjectData][cplighthouse.core.abstract_layer.ProjectData]" %}
{%set java_identifier_plugin = "[JavaIdentifierPlugin][cplighthouse.plugins.stack_identification.java_identifier.JavaIdentifierPlugin]" %}
## A simple identifier plugin

Many different technology stacks can be identified by looking at the files and folders of a repository. For example, a Java stack can be identified by looking at the `pom.xml` file, and a Python stack can be identified by looking at the `requirements.txt` or `pyproject.toml` files. We call these files metadata files.

### Metadata files
Metadata files contain information about the stack, such as the name of the stack, the version of the stack, and the dependencies of the stack. In the following example, the `{{ pom_xml_name }}` file contains the name of the stack, its version, and dependencies.

```Xml linenums="1" title="{{ pom_xml_name }}" hl_lines="11-12 17 20 24"
{! {{ pom_xml }} !}
```

1. The fully qualified name by combining tags `groupId` and `artifactId` is `com.example.demo`
2. You can tell that the stack is a Java stack because the `{{ pom_xml_name }}` file contains the `java.version` tag
3. The stack depends on `spring-boot-starter-web`
4. The stack depends on `junit` version `4.12`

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

{{ repo.short_name }} architecture provides a way to combine different strategies to identify many stacks through plugins. For example, it's possible to implement a plugin that identifies a Java stack by looking for the `pom.xml` file, and another plugin that identifies a Java stack by looking for the `build.gradle` file. The first plugin will identify Java stacks that use Maven, and the second plugin will identify Java stacks that use Gradle. This helps you identify more stacks by implementing small plugins.

### Implementing a plugin
To implement a plugin, you have to inherit from the {{ plugin_abstract_class }} class (more on that later) or one of its subclasses, and save your implementation under the `{{ modules.plugins }}` module. {{ repo.short_name }} will automatically look for plugins under the `{{ modules.plugins }}` module, so you don't have to do anything else to load it.

#### Simple Identification

The easiest way to implement a very simple plugin that identifies a stack by looking at the files and folders of a repository is to inherit from {{ simple_plugin_abstract_class }}, setup the metadata and implement one method ({{ load_metadata_method }}). It is easy, we will go through it step by step.


```Python linenums="1" title="{{ tutorial_name }}"
{! {{ tutorial_file }} !}
```

##### Imports
```Python linenums="4"
{! {{ tutorial_file }} [ln:4-9] !}
```

We will create a class which inherits from the {{ simple_plugin_abstract_class }} class. The {{ dependency_class }} and {{ project_data_class }} classes will be used on our implementation. We will talk about them as we go.

##### Stack Metadata

There are some metadata that define the characteristics of the technology stack that will be identified by this plugin. The {{ simple_plugin_abstract_class }} has three mandatory attributes: `NAME`, `VERSION`, and `SOURCE_EXTENSIONS`. The metadata also has two mutually exclusive attributes: `BUILD_DESCRIPTORS`, and `BUILD_DESCRIPTORS_EXTENSIONS`. They are all exemplified below.

```Python linenums="12"
{! {{ tutorial_file }} [ln:12-15] !}
```

1. The `NAME` attribute is the name of the technology stack
2. The `VERSION` attribute is a version range of the technology stacks this plugin can identify. So if
   your plugin can only identify the version `1.0.0`, that's what you will use. Alternatively, you can
   use something like `>=2.0` (if your plugin can only identify versions 2.0 or above) or `^3.2` (if your plugin can identify versions between 3.2 and 4) for example. This is not the exact version of the technology stack, but a range of versions that your plugin can identify.
3. The `BUILD_DESCRIPTORS` attribute expects a list with the exact names of the metadata files that will be used to identify the technology stack. For example, if you are implementing a plugin that identifies a Java stack by looking for the `pom.xml` file, you will use `["pom.xml"]` as the value of the `BUILD_DESCRIPTORS` attribute. If you are implementing a plugin that identifies a Python stack by looking for the `poetry` or `pip` definitions, you will use `["pyproject.toml", "requirements.txt"]` as the value of the `BUILD_DESCRIPTORS` attribute. This attribute is mutually exclusive with the `BUILD_DESCRIPTORS_EXTENSIONS` attribute. You can use only one of them. It is useful if you are implementing a plugin that identifues a stack like C# stack by looking for a `csproj` file with an arbitrary name, you will use `["csproj"]` as the value of the `BUILD_DESCRIPTORS_EXTENSIONS` attribute; this way you can find a `project_a.csproj` build descriptor as well as a `project_b.csproj`.
4. The `SOURCE_EXTENSIONS` attribute expects a list of all the file extensions that will be used to identify the source files of the technology stack. For example, if you are implementing a plugin that identifies a Java stack by looking for the `java` files, you will use `["java"]` as its value. If you are implementing a plugin that identifies a JavaScript stack by looking for the `js`, `html`, and `css` files, you will use `["js","html","css"]` as the value of the `SOURCE_EXTENSIONS` attribute.

Defining this metadata is enough to describe the compatible technology stacks in a way that {{ simple_plugin_abstract_class }} can do the heavy lifting - this class implements all the logic to find the related metadata files and the correspondent source files, so you don't have to. All you have to implement is the {{ load_metadata_method }} method.

##### load_metadata_object()

The {{ load_metadata_method }} method is a generator that yields {{ project_data_class }} objects. The {{ project_data_class }} has four mandatory attributes: `name`, `path`, `dependencies`, and `source_folders`. The method was designed as a generator because it is possible to identify several different projects using that same technology stack in a single repository. A good example of this is a repository that contains a backend and a frontend project. Both projects can be identified as Java projects, but they are different projects. Implementing {{ load_metadata_method }} as a generator allows you to identify both projects if you can identify them from your metadata, just create a loop and yield a {{ project_data_class }} object for each project.

```Python linenums="18"
{! {{ tutorial_file }} [ln:18-30] !}
```

1. The [Generator](https://docs.python.org/3/library/typing.html#typing.Generator) type hint indicates that
   the {{ load_metadata_method }} method is a [generator](https://realpython.com/introduction-to-python-generators/)
   that yields {{ project_data_class }} objects.
2. `path` is a [Path](https://docs.python.org/3/library/pathlib.html#basic-use) pointing to one of the
   `BUILD_DESCRIPTORS_EXTENSIONS` you defined in the [metadata](#stack-metadata). You can
   just read it and start extracting metadata information from it.
3. The {{ dependency_class }} object represents a dependency of the technology stack. It has two mandatory
   attributes: `name` and `version`. This object is meant to represent a dependency of the technology stack,
   not a dependency of your plugin. So if your plugin depends on `requests`, you don't need to add it here.
   The idea is that if you are implementing a plugin that identifies a Java stack, you can use the
   {{ dependency_class }} object to represent the Java dependencies of the stack. Find the dependencies of
   the stack and create a {{ dependency_class }} object for each one of them.
4. The {{ project_data_class }} object is a data class that represents a technology stack. It has four mandatory
   attributes: `name`, `path`, `dependencies`, and `source_folders`.
5. This example uses the `yield` keyword to return the {{ project_data_class }} object. This is because the
   {{ load_metadata_method }} method is a generator. If you are not familiar with generators, you can read
   more about them [here](https://realpython.com/introduction-to-python-generators/). If you are not familiar
   with the `yield` keyword, you can read more about it [here](https://realpython.com/introduction-to-python-generators/#the-python-yield-keyword).
   This simple example yields only one {{ project_data_class }} object, but you can yield as many as you want.

This generator design allows you to potentially identify a huge number of projects very efficiently because you don't have to load all the metadata at once. You can load the metadata for a project, yield the {{ project_data_class }}, and then load the metadata for the next project. This is very useful when you are dealing with huge repositories that contain a lot of projects.

For a similar example, check the {{ java_identifier_plugin }} plugin.
