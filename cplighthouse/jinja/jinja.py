import json
from pathlib import Path

from jinja2 import Environment, FileSystemLoader


class Template:
    def __init__(self):
        self.name = str
        self.template = None
        self.path_file = Path
        self.json_info = dict
        self.data_dict = dict
        self.dependency_list = []

    def load_template(self):
        loader = FileSystemLoader("cplighthouse/jinja/templates")
        env = Environment(loader=loader)
        template = env.get_template("homepage.html")
        self.template = template

    def write_template(self, file):
        render = self.template.render(
            name=self.name,
            data_dict=self.data_dict,
            dependency_list=self.dependency_list,
        )
        file.write(render)

    def set_dependency_list(self):
        for section in self.data_dict:
            if "dependencies" == section:
                dependency_list = self.data_dict[section]
                self.dependency_list = dependency_list

    def fill_in_template(self, path_data_json: Path, path_file_to_write: Path):
        with open(path_data_json, "r", encoding="utf-8") as file:
            json_info = json.load(file)

        self.json_info = json_info
        self.path_file = path_file_to_write

        with open(self.path_file, "w", encoding="utf-8") as file:
            for title_json in json_info:
                self.name = title_json
                text = json_info[title_json]
                for data_dict in text:
                    self.data_dict = data_dict

            self.set_dependency_list()
            self.write_template(file)


def creating_template(path_data_json: Path, path_file_to_write: Path):
    template = Template()
    template.load_template()
    template.fill_in_template(path_data_json, path_file_to_write)
