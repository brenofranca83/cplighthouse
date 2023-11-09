import json
from pathlib import Path

from jinja2 import Environment, FileSystemLoader


class Template:
    def __init__(self):
        self.name = str
        self.template = None
        self.path_file = Path
        self.json_info = dict
        self.projects_list = list

    def load_template(self):
        loader = FileSystemLoader("cplighthouse/jinja/templates")
        env = Environment(loader=loader)
        env.filters["path_treatment"] = path_treatment
        template = env.get_template("homepage.html")
        self.template = template

    def write_template(self, file):
        render = self.template.render(name=self.name, projects_list=self.projects_list)
        file.write(render)

    def fill_in_template(self, path_data_json: Path, path_file_to_write: Path):
        with open(path_data_json, "r", encoding="utf-8") as file:
            json_info = json.load(file)

        self.json_info = json_info
        self.path_file = path_file_to_write

        with open(self.path_file, "w", encoding="utf-8") as file:
            for title_json in json_info:
                self.name = title_json
                projects_list = json_info[title_json]
                self.projects_list = projects_list
                self.write_template(file)


def creating_template(path_data_json: Path, path_file_to_write: Path):
    template = Template()
    template.load_template()
    template.fill_in_template(path_data_json, path_file_to_write)


def path_treatment(string: str):
    path = Path(string)
    path_absolute = path.resolve()
    repository_path = Path(".")
    repository_path = repository_path.resolve()
    if path_absolute.is_relative_to(repository_path):
        relative_path = path_absolute.relative_to(repository_path)
    else:
        repository_path_parent = repository_path.parent
        relative_path = path_absolute.relative_to(repository_path_parent)
        relative_path = ".." / relative_path
    relative_path_str = str(relative_path)
    relative_path_str_simplified = simplify_path(relative_path_str)
    return relative_path_str_simplified


def simplify_path(path_str: str):
    if len(path_str) >= 104:
        path_str_strip = path_str.split("/")
        if len(path_str_strip) > 4:
            path_str = f"{path_str_strip[0]}/{path_str_strip[1]}/.../{path_str_strip[-2]}/{path_str_strip[-1]}"
    return path_str
