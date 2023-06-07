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
