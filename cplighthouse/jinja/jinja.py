from pathlib import Path
from shutil import copy

from jinja2 import Environment, FileSystemLoader


class ProjectReportHtml:
    def load_template(self):
        loader = FileSystemLoader(get_templates_folder_path())
        env = Environment(loader=loader)
        env.filters["path_to_logo"] = path_to_logo_cplighthouse
        self.template = env.get_template("project_report.html")

    def create_report(self, project_report, path_file_to_write: Path):
        self.project_report = project_report
        self.path_file_to_write = path_file_to_write
        render = self.template.render(
            project_list=[project_report],
            path_file_to_write=Path(self.path_file_to_write),
        )

        with open(self.path_file_to_write, "w", encoding="utf-8") as file:
            file.write(render)


class Report:
    def load_template(self):
        loader = FileSystemLoader(get_templates_folder_path())
        env = Environment(loader=loader)
        env.filters["path_relative_to_the_repository"] = path_relative_to_the_repository
        env.filters["simplify_path"] = simplify_path
        env.filters["path_to_logo"] = path_to_logo_cplighthouse
        template = env.get_template("homepage.html")
        self.template = template

    def use_template_to_write_report_in_string(self, file):
        render = self.template.render(
            stack_list=self.json_info, path_file_to_write=self.path_file
        )
        self.write_report_in_file(file, render)

    def write_report_in_file(self, file, render):
        file.write(render)

    def create_report(self, json_info, path_file_to_write: Path):
        self.json_info = json_info
        self.path_file = path_file_to_write

        with open(self.path_file, "w", encoding="utf-8") as file:
            self.use_template_to_write_report_in_string(file)


def creating_report(json_info: dict, path_file_to_write: Path):
    template = Report()
    template.load_template()
    template.create_report(json_info, path_file_to_write)


def creating_project_report(project_report, path_file_to_write):
    template = ProjectReportHtml()
    template.load_template()
    template.create_report(project_report, path_file_to_write)


def path_relative_to_the_repository(source_folders: list, path):
    if isinstance(path, list):
        for path_file in path:
            path_relative = path_relative_to_the_repository(source_folders, path_file)
            index = path.index(path_file)
            path[index] = path_relative
    else:
        path_relative = path_relative_to_the_source_folder(path, source_folders)
        if path_relative is not None:
            return path_relative

        source_folders_parent = []
        for source_folder in source_folders:
            source_folder = Path(source_folder).parent
            source_folders_parent.append(str(source_folder))

        path_relative = path_relative_to_the_repository(source_folders_parent, path)

    return path_relative


def path_relative_to_the_source_folder(path: Path, source_folders: list):
    path = Path(path)
    if len(path.parts) == 2:
        return path

    for source_folder_path in source_folders:
        source_folder_path = Path(source_folder_path)
        source_folder = str(source_folder_path)
        source_folder_str = source_folder_path.parts[-1]
        path_list = list(path.parts)
        x = 0
        for folder in path_list:
            if folder == source_folder_str:
                path_deleted = []
                for _ in range(x):
                    path_deleted.append(path_list[0])
                    path_list.pop(0)

                path_deleted.append(path_list[0])
                path_deleted = Path().joinpath(*path_deleted)
                path_deleted_str = str(path_deleted)
                path_relative = Path().joinpath(*path_list)

                if path_deleted_str == source_folder:
                    return str(path_relative)
            x += 1

    return None


def simplify_path(path: Path):
    path = Path(path)
    path_str = str(path)
    length = len(path_str)
    if length >= 89:
        surplus_characters = length - 89
        number_of_characters_to_remove = surplus_characters + 3
        number_of_characters_to_remove_each_side = number_of_characters_to_remove // 2
        center_of_str = (length // 2) - 1

        path_str = remove_characters(
            path_str, number_of_characters_to_remove_each_side, center_of_str
        )

        length = len(path_str)
        center_of_str = (length // 2) - 1

        if number_of_characters_to_remove % 2 == 0:
            path_str = remove_characters(
                path_str, number_of_characters_to_remove_each_side, center_of_str + 1
            )

        else:
            path_str = remove_characters(
                path_str,
                number_of_characters_to_remove_each_side + 1,
                center_of_str + 1,
            )

        path_str_list = list(path_str)
        path_str_list.insert(center_of_str + 1, "...")
        path_str = "".join(path_str_list)

    return path_str


def remove_characters(
    path_str: str, number_of_characters_to_remove: int, center_of_str: int
):
    i = 0
    path_str_list = list(path_str)
    while i < number_of_characters_to_remove:
        path_str_list.pop(center_of_str)
        i += 1

    path_str = "".join(path_str_list)
    return path_str


def path_to_logo_cplighthouse(path_file_to_write: Path):
    path_logo = get_logo_path()
    path_file_to_write_absolute = path_file_to_write.absolute()
    if path_logo.parent != path_file_to_write_absolute.parent:
        copy(path_logo, path_file_to_write.parent)

    return "logo.png"


def get_logo_path():
    path_to_current_file = Path(__file__)
    path_to_current_folder = path_to_current_file.parent
    logo_folder = path_to_current_folder / "templates"
    path_logo = logo_folder / "logo.png"
    return path_logo


def get_templates_folder_path():
    path_to_current_file = Path(__file__)
    path_to_current_folder = path_to_current_file.parent
    template_folder = path_to_current_folder / "templates"
    return template_folder
