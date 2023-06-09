![project logo](assets/logo.png){width="300px" .center}
# Continuous Practices Light House

**cplighthouse** is a CLI tool that instantiates a method to detect evidence of potential technical challenges to adopting practices like **Continuous Integration (CI)**, **Delivery (CDE)**, and **Deployment (CD)**. **Continuous Practices (CP)** abbreviates all those practices in a single acronym.

## Too long; Didn't read (TLDR)
Install the tool and run the analysis on your repository to get feedback about potential challenges to adopting continuous practices.

{% include "templates/cards.html" %}

## Installing and Running

=== "From pip"

    To install `{{repo.cli}}` you need [Python 3.11](https://docs.python.org/3/whatsnew/3.11.html) and a personal access token to access the [{{ repo.short_name }} repository]({{ repo.url }}). You can get one by following the instructions on [GitLab's documentation](https://docs.gitlab.com/ee/user/profile/personal_access_tokens.html#creating-a-personal-access-token). Once you have your token, you can install `{{repo.cli}}` by running the following command:
    <div class="termy">
    ``` console
    $ pip install {{repo.cli}} --index-url https://__token__:your_personal_token@gitlab.com/api/v4/projects/43757621/packages/pypi/simple
    ---> 100%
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

    ??? note "What's happening here?"
        1. Make sure you have Python 3.11 installed before you proceed
        2. Get a personal access token to access the [{{ repo.short_name }} repository]({{ repo.url }})
        3. Install `{{repo.cli}}` using a regular `pip` command, the only difference is that you have to point to the project package registry instead of the public `pypi` and use your own `personal access token` to authenticate.
        4. Finally, run the tool

    ??? tip "Virtual environment"
        It's not mandatory, but we highly recommend you to use a virtual environment to install `{{repo.cli}}`. You can find more information about virtual environments [here](https://docs.python.org/3/tutorial/venv.html).

    Contact us if you need a token.


=== "From Repository"

    You need [Python 3.11](https://docs.python.org/3/whatsnew/3.11.html) and [Poetry](https://python-poetry.org/docs/#installation)
    <div class="termy">
    ``` {.console .no-copy}
    $ python --version
    Python <span style="color: green;">3.11.1</span>
    $ poetry --version
    Poetry version <span style="color: green;">1.3.2</span>
    $ git clone {{ repo.ssh_clone_url }}
    ---> 100%
    $ cd cplighthouse
    $ poetry install
    ---> 100%
    $ poetry shell
    $ {{ commands.run }}
    <span style="color: orange;">Usage:</span> {{ commands.run }} [OPTIONS] COMMAND [ARGS]...
    <span style="color: gray;">Try '{{ commands.run }} --help' for help.</span>
    <span style="color: red;">╭─ Error ─────────────────────────────────────────╮</span>
    <span style="color: red;">│ </span><span style="color: white;">Missing command.</span><span style="color: red;">                                │</span>
    <span style="color: red;">╰─────────────────────────────────────────────────╯</span>
    ```
    </div>

    !!! info "Don't worry about the `Missing command` error"
        It means the tool is working, but you didn't pass any command to it. Run `cplighthouse --help` to see the available commands.

    ??? note "What's happening here?"
        1. Make sure you have Python 3.11 and Poetry installed (prefer latest poetry version, but 1.3.2 is the current minimum)
        2. Clone the repository using a clone url
        3. Enter the repository folder
        4. Use [Poetry](https://python-poetry.org/docs/#installation) to install the dependencies in a fresh virtual environment
        5. Enter this virtual environment
        6. Finally, run the tool

## Running it
<div class="termy">
``` {.console .no-copy}
$ {{commands.identify}} simple_java_folder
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

Congratulations, you have just executed the `identify-stack` analysis on folder that had a java project! Now the analysis results are in the `{{ commands.default_json_file }}` file, and you can open it with your favorite JSON viewer.
``` {.json title="{{ commands.default_json_file }}" linenums="1"}
{
    "java >=8": [
        {
            "name": "com.example.demo",
            "path": "simple_java_folder/demo/pom.xml",
            "dependencies": [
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
            "source_folders": [
                "simple_java_folder/demo"
            ],
            "source_files": [
                "simple_java_folder/demo/src/test/java/com/example/demo/DemoApplicationTests.java",
                "simple_java_folder/demo/src/main/java/com/example/demo/DemoApplication.java"
            ]
        }
    ]
}
```
## Get the embedded help
<div class="termy">
``` console
<span style="color: orange;">$</span> {{commands.run}} <span style="color: green;">--help</span>
```
</div>

## Concepts

There are many different challenges to CP adoption, and they can be very different from each other:

- Maybe people resist changing processes and practices inside a team (a cultural challenge);
- Maybe people don't integrate code very often (a challenge related to development practices);
- Maybe the system still uses a legacy technology that makes it hard to automate processes (a technology-related challenge);
- Maybe the software architecture doesn't help to adopt better software development practices;
- and so on...

Some CP adoption challenges are socio-technical; they might not be subject to automated detection: How to tell that people are resisting process changes?

Other challenges might leave a trace or a piece of evidence that could indicate their presence upon automated detection. For example, repository mining could tell how often people integrate code in a repository, technology stack detection could reveal the use of deprecated technologies that make automation harder, a dynamic analysis could pinpoint problems to CP adoption at run-time, etc.

A recurrent pain point among practitioners is that they often struggle to adopt CP for a long time before identifying them correctly. For example, you cannot get better from a bad right knee if you operate the left one. Therefore, it may take a long time from when a technical challenge becomes present to when it stops being a problem. In the meantime, companies lose money; competition catches up; users are dissatisfied with quality problems; operations personnel stress out, and many other issues might hurt the entire software ecosystem.

This project's goal is to support professionals involved in any way with software development in the context of adopting CP. Many times professionals start fresh on an ongoing project with a clear goal: to enhance current results and indicators like reducing the cost per feature, increasing the throughput of new features, reducing the rate of bugs found in production by customers (or getting rid of them entirely), and many more. Often the route to these results includes efforts to improve software engineering practices. Unfortunately, challenges to CP adoption get in the way of enhancing those practices. It is better to detect them earlier than later, and that is where this project can assist professionals.

The method implemented by this tool focuses on detecting potential CP adoption problems ASAP. This way, professionals can have earlier and better information to decide where to focus improvement efforts. For example, is it in the process? Is it in software development practices? Is it in architecture? Is it in code quality? Is it in outdated technologies? Unfortunately, too many breakpoints make it hard to be aware of potential challenges hindering software development teams.

So, install the tool, run the analysis against your repository, and get feedback.

`{{ repo.long_name }}` version <span style="color: green;">{{ repo.version }}</span>
