import json
from pathlib import Path

from jinja2 import Environment, FileSystemLoader


class Report:
    def load_template(self):
        loader = FileSystemLoader("cplighthouse/jinja/templates")
        env = Environment(loader=loader)
        env.filters["simplify_path"] = simplify_path
        template = env.get_template("homepage.html")
        self.template = template

    def use_template_to_write_report_in_string(self, file):
        render = self.template.render(stack_list=self.json_info)
        self.write_report_in_file(file, render)

    def write_report_in_file(self, file, render):
        file.write(render)

    def create_report(self, path_data_json: Path, path_file_to_write: Path):
        with open(path_data_json, "r", encoding="utf-8") as file:
            json_info = json.load(file)

        self.json_info = json_info
        self.path_file = path_file_to_write

        self.editing_path_to_relative_path()

        with open(self.path_file, "w", encoding="utf-8") as file:
            self.use_template_to_write_report_in_string(file)

    def editing_path_to_relative_path(self):
        source_folders = self.get_source_folders()
        self.change_paths(source_folders)

    def get_source_folders(self):
        source_folders = []
        for stack in self.json_info:
            for project in self.json_info[stack]:
                for section in project:
                    if section == "source_folders":
                        for source_folder in project[section]:
                            source_folder_split = source_folder.split("/")
                            source_folder_relative = Path(source_folder_split[-1])
                            source_folders.append(source_folder_relative)
                            index = project[section].index(source_folder)
                            project[section][index] = "."

        return source_folders

    def change_paths(self, source_folders: list):
        for stack in self.json_info:
            for project in self.json_info[stack]:
                for section in project:
                    if section in ("path", "source_files"):
                        path_relative = path_treatment(project[section], source_folders)
                        if "path" == section:
                            project[section] = path_relative


def creating_report(path_data_json: Path, path_file_to_write: Path):
    template = Report()
    template.load_template()
    template.create_report(path_data_json, path_file_to_write)


def path_treatment(path: str, source_folders):
    if isinstance(path, list):
        for path_file in path:
            path_relative = path_treatment(path_file, source_folders)
            index = path.index(path_file)
            path[index] = path_relative
    else:
        for source_folder in source_folders:
            path_split = path.split("/")
            x = 0
            for folder in path_split:
                if folder == source_folder.name:
                    for _ in range(x):
                        path_split.pop(0)
                    break
                x += 1

            path_relative = "/".join(path_split)
            if path_relative != path:
                return path_relative
    return path


def simplify_path(path_str: str):
    if len(path_str) >= 89:
        path_str_strip = path_str.split("/")
        if len(path_str_strip) > 4:
            path_str = (
                f"{path_str_strip[0]}/{path_str_strip[1]}/.../"
                f"{path_str_strip[-2]}/{path_str_strip[-1]}"
            )
    return path_str
