# Getting Started

## Requirements

The only requirement to run `{{repo.cli}}` is to have `Python 3.11` or higher installed on your machine. You can check if you have it installed by running the following command:
<div class="termy">
``` {.console .no-copy}
$ python --version
Python 3.11.1
```
</div>

If you don't have Python 3.11 or higher installed, you can download it from [Python's website](https://www.python.org/downloads/). If you are on Windows, you can also download it from [Microsoft Store](https://apps.microsoft.com/store/detail/python-311/9NRWMJP3717K?hl=en-us&gl=us&activetab=pivot%3Aoverviewtab).
Alternatively, you can use something like [pyenv](https://github.com/pyenv/pyenv) or [asdf](https://asdf-vm.com/) to manage your Python versions. Actually, we recommend you to use a version manager, as it will make your life so much easier.

??? tip "Virtual Environments"

    We highly recommend you to also use a virtual
    environment to install `{{repo.cli}}` on. This
    way, the dependencies of `{{repo.cli}}` will
    not conflict with libraries you might have
    installed on your system. If you don't know
    what a virtual environment is, you can read
    more about it on [Python's documentation](https://docs.python.org/3/tutorial/venv.html).

## Installation

To install `{{repo.cli}}` you need a personal access token to access the [{{ repo.short_name }} repository]({{ repo.url }}). You can get one by following the instructions on [GitLab's documentation](https://docs.gitlab.com/ee/user/profile/personal_access_tokens.html#creating-a-personal-access-token). Once you have your token, you can install `{{repo.cli}}` by running the following command:
<div class="termy">
``` console
$ pip install {{repo.cli}} --index-url https://__token__:your_personal_token@gitlab.com/api/v4/projects/43757621/packages/pypi/simple
---> 100%
```
</div>

??? tip "your_personal_token"

    Replace `your_personal_token` string with your own personal access token.

That's it! You are ready to go!

You may also want to install shell completion for `{{repo.cli}}` to make your life easier, we have support for `bash`, `zsh`, `fish`, `powershell`, and `pwsh`. To install it, just specify the shell you want to install it on:
``` {.console .no-copy}
$ {{ commands.run }} --install-completion zsh # (1)!
Shells.zsh completion installed in /Users/user/.zfunc/_{{repo.cli}}
Completion will take effect once you restart the terminal
```

1. :information_source: installing completion on `zsh` is just an example, you
    can install it on any shell you want. Try `{{ commands.run }} --help` to see all shell options.

Restart your shell and try it out:
<div class="termy">
``` {.console .no-copy}
$ {{ commands.run }}
<span style="color: orange;">Usage:</span> {{ commands.run }} [OPTIONS] COMMAND [ARGS]...
<span style="color: gray;">Try '{{ commands.run }} --help' for help.</span>
<span style="color: red;">╭─ Error ─────────────────────────────────────────╮</span>
<span style="color: red;">│ </span><span style="color: white;">Missing command.</span><span style="color: red;">                                │</span>
<span style="color: red;">╰─────────────────────────────────────────────────╯</span>
```
</div>

!!! info "Don't worry about the `Missing command` error"
    It means the tool is working, but you didn't pass any command to it. Run `{{ commands.run }} --help` to see the available commands.

## Using the CLI
### Identifying a Technology Stack
{%set example_folder = "simple_java_folder" %}

Identifying a technology stack is as simple as running `{{commands.identify}}` command. You can identify a single stack, or several stacks in a whole repository. Let's start with a simple example, identifying a single stack:

Imagine you have a simple repository on folder `{{example_folder}}`, and you want to identify it and extract metadata from it. You can do it by running the following command:

<div class="termy">
``` {.console .no-copy}
$ {{commands.identify}} {{example_folder}}
┏━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Project Index java >=8 ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━┩
│ com.example.demo       │
└────────────────────────┘
Writing JSON output to <span style="color: darkgreen;">{{ commands.default_json_file }}</span>
<span style="color: darkgreen;">Tech Stack identification</span> <span style="color: darkred;">──────────────────────────────</span>
<span style="color: darkgreen;">Processing angular stack</span>  <span style="color: darkred;">──────────────────────────────</span>
<span style="color: darkgreen;">Processing aspnet stack</span>   <span style="color: darkred;">──────────────────────────────</span>
<span style="color: darkgreen;">Processing java stack</span>     <span style="color: darkred;">──────────────────────────────</span>
<span style="color: lightgreen;">Finished!</span>
```
</div>

Now a `{{ commands.default_json_file }}` file has been created with the metadata extracted from the repository. You can check the contents of the file:
``` {.json title="{{ commands.default_json_file }}" linenums="1"}
{
    "java >=8": [ // (1)
        {
            "name": "com.example.demo", // (2)
            "path": "{{example_folder}}/demo/pom.xml", // (3)
            "dependencies": [ // (4)
                {
                    "name": "org.springframework.boot.spring-boot-starter-web",
                    "version": ""
                },
                {
                    "name": "org.projectlombok.lombok",
                    "version": ""
                },
                {
                    "name": "org.springframework.boot.spring-boot-starter-test",
                    "version": ""
                }
            ],
            "source_folders": [ // (5)
                "{{example_folder}}/demo"
            ],
            "source_files": [ // (6)
                "{{example_folder}}/demo/src/test/java/com/example/demo/DemoApplicationTests.java",
                "{{example_folder}}/demo/src/main/java/com/example/demo/DemoApplication.java"
            ]
        }
    ]
}
```

1. The stack name and version compatibility. In this case, the stack name is `java` and the version compatibility is `>=8`.
   That means the plugin that identified that stack can identify any version of the stack that is greater or equal to `8`.
   In other words, the plugin can identify `java 8`, `9`, `10`, etc.
2. The project name. In this case, the project name is `com.example.demo`.
3. The path to the file that contains the project definition. In this case, the file is `{{example_folder}}/demo/pom.xml`.
4. The dependencies of the project. In this case, the project has three dependencies: `org.springframework.boot.spring-boot-starter-web`, `org.projectlombok.lombok`, and `org.springframework.boot.spring-boot-starter-test`.
5. The root source folders of the project. In this case, the project has only one source folder: `{{example_folder}}/demo`.
6. The source files of the project. In this case, the project has two source files: `DemoApplicationTests.java` and `DemoApplication.java`.

#### Single-project parameter
The `single-project` parameter is a flag that indicates whether, given the folder for stack identification, the tool should treat all folders as a single large project or as separate projects.

Notes: The default value of the parameter is True (should be treated as separate projects)

#### Git-url parameter
The `identify-stack` command has a parameter called `git-url` which, when provided with the correct URL of the repository you want to analyze, will clone the repository to your local machine.

Note: If the URL is incorrect the cloning process may fail. Make sure to provide the correct and accessible Git URL for successful cloning and analysis.

Example:
Imagine that you have the follow url: `https://gitlab.com/author/project.git`
<div class="termy">
``` {.console .no-copy}
$ {{commands.identify}} {{example_folder}} --git-url https://gitlab.com/author/project.git
```
</div>

You also can provided multiplies URLS of the repositories you want to analyze

Example:
Imagine that you have the follow urls: `https://gitlab.com/author/project.git` and `https://gitlab.com/author/project2.git`
<div class="termy">
``` {.console .no-copy}
$ {{commands.identify}} {{example_folder}} --git-url https://gitlab.com/author/project.git --git-url https://gitlab.com/author/project2.git
```
</div>

#### Html-report parameter
The `identify-stack` command has a parameter called `html-report`, this command generates an HTML report about what the tool obtained when running the `{{commands.identify}}` command. This parameter will have an optional filename, which the user can provide when executing the command:
<div class="termy">
``` {.console .no-copy}
$ {{commands.identify}} {{example_folder}} --html-report filename_example.html
```
</div>
If the filename is not provided, the default name is cplighthouse.html.

In the following image, a report was generated for the example used in the data.json in the section `Identifying a Technology Stack`. The paths in the folders and files sections have a tooltip, which allows you to see the absolute path when the mouse is over the path. Furthermore, the Project Dependencies and Source Files sections have a collapsible button that shows or hides the content of the section.

![Html report](assets/html_report_example_1_stack.png)

Explaining the sections:

`Plug-in Report (tech stack name and version compatibility)	`:
    Plug-in Report is the found tech stack and the version compatibility of our respective plug-in.

`Project Name`:
    The project name.

`Build Descriptor Path`:
    The Build Descriptor Path is the path to the file that contains the project definition.

`Project Dependencies`:
    The dependencies of the project.

`Project Source folders`:
    The root source folders of the project.

`Project Source files`:
    The source files of the project.

### Checking the cli version

You can check the version of the cli by running the following command:
<div class="termy">
``` {.console .no-copy}
$ {{ commands.run }} --version
{{ repo.cli }} <span style="color: darkgreen;">{{ repo.version }}</span>
```
</div>

### Checking the available plugins

You can check the available plugins by running the following command:
<div class="termy">
``` {.console .no-copy}
$ {{ commands.run }} plugins
                           Available Plugins
<span style="color: cyan;">IdentifierProcessPlugin</span>    <span style="color: magenta;">ConsoleTracker</span>            <span style="color: green;">Tracks the pro...</span>
<span style="color: cyan;">IdentifierProcessPlugin</span>    <span style="color: magenta;">ProjectMetadataTracker</span>    <span style="color: green;">Tracks all the...</span>
<span style="color: cyan;">IdentifierPlugin</span>           <span style="color: magenta;">AngularIdentifierPlugin</span>   <span style="color: green;">Identifies Angular</span>
<span style="color: cyan;">IdentifierPlugin</span>           <span style="color: magenta;">ASPNetIdentifierPlugin</span>    <span style="color: green;">Identifies ASPNet</span>
<span style="color: cyan;">IdentifierPlugin</span>           <span style="color: magenta;">JavaIdentifierPlugin</span>      <span style="color: green;">Identifies Java</span>
<span style="color: cyan;">IdentifierPlugin</span>           <span style="color: magenta;">ReactIdentifierPlugin</span>     <span style="color: green;">Identifies React</span>
```
</div>

Check the [{{ repo.changelog.name }}]({{ repo.changelog.url }}) to see what's new in each version.
