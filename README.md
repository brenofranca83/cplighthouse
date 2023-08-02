# Continuous Practices Light House

[CPLightHouse](https://unicamp_laser.gitlab.io/cplighthouse/) is a CLI tool that instantiates a method to detect evidence of potential technical challenges to adopting practices like Continuous Integration (CI), Delivery (CDE), and Deployment (CD). Continuous Practices (CP) abbreviates all those practices in a single acronym.

### Too long; Didn't read (TLDR): install the tool and run the analysis on your repository to get feedback about potential challenges to adopting continuous practices.

### How to use it without installing it?
First, install [poetry](https://python-poetry.org/docs/#installation) and then run the following commands:
```shell
git clone git@gitlab.com:unicamp_laser/cplighthouse.git
cd cplighthouse
poetry install
poetry run python -m cplighthouse.cli identify-stack your_project_folder --json-output data.json
cat data.json
```

### Or enter the virtual environment...
using poetry to activate the virtual environment
```shell
poetry shell
```
manually activating the virtual environment
```shell
source .venv/bin/activate
```

### **... and run the analysis**
```shell
python -m cplighthouse.cli identify-stack your_project_folder --verbose
```

#### **Export the analysis result to a json**
```shell
python -m cplighthouse.cli identify-stack your_project_folder --json-output
```

#### **Get the embedded help**
```shell
python -m cplighthouse.cli --help
```

### Contributing

#### **Install [pre-commit](https://pre-commit.com/) to lint before commiting**
```shell
pre-commit install
```

Lint all files before commiting

```shell
pre-commit run --all-files
```

#### **Run the tests**
```shell
coverage run --branch -m pytest
coverage report --show-missing
coverage html
open htmlcov/index.html
```

#### **Use [commitizen](https://commitizen-tools.github.io/commitizen/) to commit**
Commitizen will help crafting good commit messages compatible with [semantic versioning](https://semver.org/).
This project uses [semantic versioning](https://semver.org/) to generate new release automatically.

## Concepts

There are many different challenges to CP adoption, and they can be very different from each other:
* Maybe people resist changing processes and practices inside a team (a cultural challenge);
* Maybe people don't integrate code very often (a challenge related to development practices);
* Maybe the system still uses a legacy technology that makes it hard to automate processes (a technology-related challenge);
* Maybe the software architecture doesn't help to adopt better software development practices;
* and so on...

Some CP adoption challenges are socio-technical; they might not be subject to automated detection: How to tell that people are resisting process changes?

Other challenges might leave a trace or a piece of evidence that could indicate their presence upon automated detection. For example, repository mining could tell how often people integrate code in a repository, technology stack detection could reveal the use of deprecated technologies that make automation harder, a dynamic analysis could pinpoint problems to CP adoption at run-time, etc.

A recurrent pain point among practitioners is that they often struggle to adopt CP for a long time before identifying them correctly. For example, you cannot get better from a bad right knee if you operate the left one. Therefore, it may take a long time from when a technical challenge becomes present to when it stops being a problem. In the meantime, companies lose money; competition catches up; users are dissatisfied with quality problems; operations personnel stress out, and many other issues might hurt the entire software ecosystem.

This project's goal is to support professionals involved in any way with software development in the context of adopting CP. Many times professionals start fresh on an ongoing project with a clear goal: to enhance current results and indicators like reducing the cost per feature, increasing the throughput of new features, reducing the rate of bugs found in production by customers (or getting rid of them entirely), and many more. Often the route to these results includes efforts to improve software engineering practices. Unfortunately, challenges to CP adoption get in the way of enhancing those practices. It is better to detect them earlier than later, and that is where this project can assist professionals.

The method implemented by this tool focuses on detecting potential CP adoption problems ASAP. This way, professionals can have earlier and better information to decide where to focus improvement efforts. For example, is it in the process? Is it in software development practices? Is it in architecture? Is it in code quality? Is it in outdated technologies? Unfortunately, too many breakpoints make it hard to be aware of potential challenges hindering software development teams.

So, install the tool, run the analysis against your repository, and get feedback.
