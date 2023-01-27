from pathlib import Path


def create_project_in_folder(project: str, folder: str):
    """
    Creates a project in a given folder
    """
    root_folder = Path(".")
    fixture_folder = Path(__file__).parent
    path = root_folder if folder == "root" else Path(folder)
    print(f"project {project} created in {path} folder!")
    print(f"fixture folder {fixture_folder}")
