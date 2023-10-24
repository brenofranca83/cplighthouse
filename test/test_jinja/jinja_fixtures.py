from ..base_fixtures import create_project

data_json_with_1_project = r"""
{
    "aspnet ^8": [
        {
            "name": "test.csproj",
            "path": "/home/pedro/cplighthouse/test/test_fixture_data_folder/test.csproj",
            "dependencies": [
                {
                    "name": "BuildBundlerMinifier",
                    "version": "3.2.449"
                },
                {
                    "name": "Microsoft.EntityFrameworkCore",
                    "version": "7.0.0"
                },
                {
                    "name": "Microsoft.EntityFrameworkCore.Design",
                    "version": "7.0.0"
                },
                {
                    "name": "Microsoft.EntityFrameworkCore.Relational",
                    "version": "7.0.0"
                },
                {
                    "name": "Microsoft.EntityFrameworkCore.SqlServer",
                    "version": "7.0.0"
                },
                {
                    "name": "Microsoft.VisualStudio.Web.BrowserLink",
                    "version": "2.2.0"
                },
                {
                    "name": "NSwag.AspNetCore",
                    "version": "13.18.0"
                },
                {
                    "name": "Pomelo.EntityFrameworkCore.MySql",
                    "version": "7.0.0-alpha.1"
                }
            ],
            "source_folders": [
                "/home/pedro/cplighthouse/test/test_fixture_data_folder"
            ],
            "source_files": [
                "/home/pedro/cplighthouse/test/test_fixture_data_folder/Program03.cs",
                "/home/pedro/cplighthouse/test/test_fixture_data_folder/Program01.cs",
                "/home/pedro/cplighthouse/test/test_fixture_data_folder/Program02.cs"
            ]
        }
    ]
}
"""


def make_data_json(folder_path):
    project_files = {
        "data.json": data_json_with_1_project,
        "output.html": None,
    }
    return create_project(folder_path, project_files)
