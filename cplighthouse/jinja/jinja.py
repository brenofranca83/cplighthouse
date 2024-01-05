import json
from pathlib import Path

from jinja2 import Environment, FileSystemLoader


class Report:
    def load_template(self):
        loader = FileSystemLoader("cplighthouse/jinja/templates")
        env = Environment(loader=loader)
        env.filters["change_source_folders_section"] = change_source_folders_section
        env.filters["change_paths"] = change_paths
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

        # self.editing_path_to_relative_path()

        with open(self.path_file, "w", encoding="utf-8") as file:
            self.use_template_to_write_report_in_string(file)

    def editing_path_to_relative_path(self):
        # por projeto
        for _, projects in self.json_info.items():
            for project in projects:
                source_folders = project["source_folders"]
                self.change_paths(source_folders, project)
                self.change_source_folders_section(source_folders, project)


def change_source_folders_section(source_folders: list, folder: str):
    if len(source_folders) == 1:
        folder = "."

    else:
        path_relative = Path(source_folders[0])
        path_is_relative = False
        while not path_is_relative:
            path_is_relative = True
            for source_folder in source_folders:
                if not Path(source_folder).is_relative_to(path_relative):
                    path_parts = source_folder.split("/")
                    path_parts.pop()
                    path_relative = "/".join(path_parts)
                    path_is_relative = False

        source_folders = [path_relative]
        folder = path_treatment(folder, source_folders)
        folder_split = folder.split("/")
        folder_split[0] = "."
        folder = "/".join(folder_split)

    return folder


def change_paths(source_folders: list, path):
    path_relative = path_treatment(path, source_folders)
    return path_relative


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
            source_folder_path = Path(source_folder)
            source_folder_str = source_folder_path.parts[-1]
            path_split = path.split("/")
            x = 0
            for folder in path_split:
                if folder == source_folder_str:
                    path_deleted = []
                    for _ in range(x):
                        path_deleted.append(path_split[0])
                        path_split.pop(0)

                    path_deleted.append(path_split[0])
                    path_deleted = "/".join(path_deleted)
                    path_relative = "/".join(path_split)

                    if path_deleted == source_folder and path_relative != path:
                        return path_relative
                x += 1

        source_folders_parent = []
        for source_folder in source_folders:
            source_folder = Path(source_folder).parent
            source_folders_parent.append(str(source_folder))

        path_relative = path_treatment(path, source_folders_parent)

    return path_relative


def simplify_path(path_str: str):
    if len(path_str) >= 89:
        path_str_strip = path_str.split("/")
        if len(path_str_strip) > 4:
            path_str = (
                f"{path_str_strip[0]}/{path_str_strip[1]}/.../"
                f"{path_str_strip[-2]}/{path_str_strip[-1]}"
            )
    return path_str
