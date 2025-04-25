{%set example_folder = "simple_tc_detector/" %}
{%set tutorial_name = "tutorial_002.py" %}
{%set tutorial_file = example_folder + tutorial_name %}
{% set tc_detector_plugin = "[TCDetectorPlugin][cplighthouse.core.plugins.tc_detectors.TCDetectorPlugin]" %}
{% set detect_tcs_abstract_method = "[detect_tcs][cplighthouse.core.plugins.tc_detectors.TCDetectorPlugin.detect_tcs]" %}

### Implementing a plugin¶

The plugins designed to detect technical challenges must inherit from the {{ tc_detector_plugin }} class or one of its subclasses. And similar to Stack Identification, their implementation should reside within the `cplighthouse.plugins` module.

#### Detection procedure

In order to identify technical challenges, plugins only need to provide an implementation for the abstract method {{ detect_tcs_abstract_method }}. This method takes a `SourceFile` object representing the file being analyzed, applies the plugin's specific detection strategy, and yields any discovered challenge as a `ChallengeInstance` object. The {{ tc_detector_plugin }} handles the task of iterating over project files, enabling plugins to concentrate only on the analysis of individual files.

The exact approach to detection may differ significantly depending on the nature of the challenge the plugin is designed to identify. Therefore, you must carefully choose an appropriate detection strategy during implementation.

```Python title="{{ tutorial_name }}" linenums="1"
{! {{ tutorial_file }} !}
```

1. This line defines the challenge that will be raised by the plugin, referencing the `IGNORED_TEST` line in the Challenge Enum.

2. The yield of a technical challenge will be done conditionally, that is, it will only be done if the detection logic discovers any problem in the analyzed file.

3. The generation of the `challenge_instance` does not necessarily need to be done in the way it is, it can also be implemented more adjacently to the detection logic, it is only imperative that the challenges are yielded in the form of a `ChallengeInstance` object.

##### Challenge definition
As seen in the example above, the technical challenge referenced by the plugin is defined through an entry in the `Challenge` Enum (in this case, the constant `IGNORED_TESTS`). This class aggregates the technical challenges that the tool is intended to detect.

Each listed challenge contains two attributes that uniquely describe it: its **title** and **category**. The category is defined in another Enum, which contains the name of the category and its type. The type, in turn, is an entry in yet another Enum that specifies the type itself (which can be either "*Technical Challenge*" or "*Non-technical Challenge*") and the corresponding abbreviation for each type.

Each of the enumerations are located on the `cplighthouse.core.technical_challenges` module.

##### Challenge instance
The `ChallengeInstance` class encapsulates the details of a detected technical challenge. It primarily contains the challenge itself (defined as menitioned before), its location within the codebase, and an optional message. Instances of this class might be created by the plugin during the detection process.

!!! info "Challenge location"
    The challenge location is defined simply by specifying the file path where the issue was found. Optionally, the line and column numbers can also be provided (default is zero for both).


#### Stack definition

You can define the stack for which the detection plugin is compatible by implementing the stacks property which should return a list of instances of the `StackDefinition` class.

```Python linenums="18"
{! {{ tutorial_file }} [ln:18-27]!}
```

1. The ProjectType object is a data class that represents the specific type of project your plugin is designed to analyze. It has four mandatory attributes: `name`, `version`, and `source_file_extensions`.

2. The Dependency object represents a dependency of the technology stack. It has two mandatory attributes: `name` and `version`. This object is meant to represent a dependency of the technology stack for which your plugin can run a detection, not a dependency of your plugin. So if your plugin depends on `requests`, you don't need to add it here.     In this example, the plugin is designed to perform detection on projects that contain JUnit (in this case, with a major version between 5 and 6), to analyze ignored tests. Therefore, it is not expected that your detection will behave correctly when executed on a project that uses Mockito in its tests, even though both are covered under the same Java project type.
