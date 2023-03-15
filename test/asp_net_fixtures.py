from pathlib import Path
from tempfile import mkdtemp


def create_simple_project_in_folder(project: str, folder: str):
    """
    Creates a project in a given folder
    """
    root_folder = Path(".")
    fixture_folder = Path(__file__).parent
    project_path = root_folder if folder == "root" else Path(folder)
    asp_net_project_path = simple_asp_net_project_with_3_cs_files(project_path)
    print(f"project {project} created in {asp_net_project_path} folder!")
    print(f"fixture folder {fixture_folder}")


asp_net_dependency_file_content = """
    <Project Sdk="Microsoft.NET.Sdk.Web">

  <PropertyGroup>
    <TargetFramework>net7.0</TargetFramework>
    <Authors>john doe</Authors>
    <Company>ACME</Company>
    <Product>Web App</Product>
    <Description>Simple Web App</Description>
    <Copyright>all rights reserved</Copyright>
    <PackageLicenseUrl></PackageLicenseUrl>
    <PackageProjectUrl>https://www.acme.com/</PackageProjectUrl>
    <Version>0.1.0</Version>
    <GenerateDocumentationFile>true</GenerateDocumentationFile>
    <NoWarn>$(NoWarn);1591</NoWarn>
  </PropertyGroup>

  <ItemGroup>
    <DotNetCliToolReference Include="Microsoft.VisualStudio.Web.CodeGeneration.Tools" Version="2.0.0" />
  </ItemGroup>

  <ItemGroup>
    <PackageReference Include="BuildBundlerMinifier" Version="3.2.449" />
    <PackageReference Include="Microsoft.EntityFrameworkCore" Version="7.0.0" />
    <PackageReference Include="Microsoft.EntityFrameworkCore.Design" Version="7.0.0">
      <PrivateAssets>all</PrivateAssets>
      <IncludeAssets>runtime; build; native; contentfiles; analyzers; buildtransitive</IncludeAssets>
    </PackageReference>
    <PackageReference Include="Microsoft.EntityFrameworkCore.Relational" Version="7.0.0" />
    <PackageReference Include="Microsoft.EntityFrameworkCore.SqlServer" Version="7.0.0" />
    <PackageReference Include="Microsoft.VisualStudio.Web.BrowserLink" Version="2.2.0" />
    <PackageReference Include="NSwag.AspNetCore" Version="13.18.0" />
    <PackageReference Include="Pomelo.EntityFrameworkCore.MySql" Version="7.0.0-alpha.1" />
  </ItemGroup>

</Project>
    """  # noqa


def make_asp_net_project(csharp_files, folder_path):
    test_folder = Path(mkdtemp()) if folder_path is None else Path(folder_path)
    csproj_file = "test.csproj"
    csproj_content = asp_net_dependency_file_content

    csproj_file_path = test_folder / csproj_file
    csproj_file_path.touch()
    with open(csproj_file_path, "w", encoding="UTF-8") as file:
        file.write(csproj_content)

    for file in csharp_files:
        file_path = test_folder / file
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.touch(exist_ok=True)

    return test_folder


def simple_asp_net_project_with_3_cs_files(folder_path=None):
    project_files = ["Program01.cs", "Program02.cs", "Program03.cs"]
    return make_asp_net_project(project_files, folder_path=folder_path)


def simple_asp_net_project_with_3_nested_cs_files(folder_path=None):
    project_files = [
        "folder01/Program01.cs",
        "folder01/Program02.cs",
        "folder02/Program03.cs",
    ]
    return make_asp_net_project(project_files, folder_path=folder_path)
