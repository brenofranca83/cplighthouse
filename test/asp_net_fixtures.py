import shutil
from contextlib import nullcontext
from pathlib import Path

from cplighthouse.core.managers import MiddlewareDispatcher
from cplighthouse.plugins.asp_net_identifier import ASPNetIdentifierPlugin

asp_net_package_reference_dependency_file_content = r"""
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

asp_net_reference_dependency_file_content = r"""<?xml version="1.0" encoding="utf-8"?>
<Project ToolsVersion="12.0" DefaultTargets="Build" xmlns="http://schemas.microsoft.com/developer/msbuild/2003">
  <Import Project="$(MSBuildExtensionsPath)\$(MSBuildToolsVersion)\Microsoft.Common.props" Condition="Exists('$(MSBuildExtensionsPath)\$(MSBuildToolsVersion)\Microsoft.Common.props')" />
  <PropertyGroup>
    <Configuration Condition=" '$(Configuration)' == '' ">Debug</Configuration>
    <Platform Condition=" '$(Platform)' == '' ">AnyCPU</Platform>
    <ProductVersion>
    </ProductVersion>
    <SchemaVersion>2.0</SchemaVersion>
    <OutputType>Library</OutputType>
    <AppDesignerFolder>Properties</AppDesignerFolder>
    <RootNamespace>TestLib</RootNamespace>
    <AssemblyName>TestLib</AssemblyName>
    <TargetFrameworkVersion>v4.5</TargetFrameworkVersion>
  </PropertyGroup>
  <PropertyGroup Condition=" '$(Configuration)|$(Platform)' == 'Debug|AnyCPU' ">
    <DebugSymbols>true</DebugSymbols>
    <DebugType>full</DebugType>
    <Optimize>false</Optimize>
    <OutputPath>bin\</OutputPath>
    <DefineConstants>TRACE;DEBUG</DefineConstants>
    <ErrorReport>prompt</ErrorReport>
    <WarningLevel>4</WarningLevel>
  </PropertyGroup>
  <ItemGroup>
    <Reference Include="CKEditor.NET, Version=3.6.6.2, Culture=neutral, PublicKeyToken=e379cdf2f8354999, processorArchitecture=MSIL">
      <SpecificVersion>False</SpecificVersion>
      <HintPath>..\Libraries\CKEditor.NET.dll</HintPath>
    </Reference>
    <Reference Include="Microsoft.CSharp" />
    <Reference Include="System.IdentityModel.Tokens.Jwt, Version=5.3.0.0, Culture=neutral, PublicKeyToken=31bf3856ad364e35, processorArchitecture=MSIL">
      <HintPath>..\packages\System.IdentityModel.Tokens.Jwt.5.3.0\lib\net45\System.IdentityModel.Tokens.Jwt.dll</HintPath>
      <Private>True</Private>
    </Reference>
    <Reference Include="System.Web.ApplicationServices" />
    <Reference Include="System" />
  </ItemGroup>
  <Import Project="$(MSBuildBinPath)\Microsoft.CSharp.targets" />
  <Import Project="$(VSToolsPath)\WebApplications\Microsoft.WebApplication.targets" Condition="'$(VSToolsPath)' != ''" />
  <Import Project="$(MSBuildExtensionsPath32)\Microsoft\VisualStudio\v10.0\WebApplications\Microsoft.WebApplication.targets" Condition="false" />
</Project>
"""  # noqa

asp_net_project_reference_dependency_file_content = r"""<?xml version="1.0" encoding="utf-8"?>
<Project ToolsVersion="12.0" DefaultTargets="Build" xmlns="http://schemas.microsoft.com/developer/msbuild/2003">
  <Import Project="$(MSBuildExtensionsPath)\$(MSBuildToolsVersion)\Microsoft.Common.props" Condition="Exists('$(MSBuildExtensionsPath)\$(MSBuildToolsVersion)\Microsoft.Common.props')" />
  <PropertyGroup>
    <Configuration Condition=" '$(Configuration)' == '' ">Debug</Configuration>
    <Platform Condition=" '$(Platform)' == '' ">AnyCPU</Platform>
    <ProductVersion>
    </ProductVersion>
    <SchemaVersion>2.0</SchemaVersion>
    <OutputType>Library</OutputType>
    <AppDesignerFolder>Properties</AppDesignerFolder>
    <RootNamespace>TestLib</RootNamespace>
    <AssemblyName>TestLib</AssemblyName>
    <TargetFrameworkVersion>v4.5</TargetFrameworkVersion>
  </PropertyGroup>
  <ItemGroup>
      <Compile Include="PackageA\some_specific_source_file_from_a.ascx.designer.cs">
      <DependentUpon>a_base_source_file_from_a.ascx</DependentUpon>
    </Compile>
    <Compile Include="PackageA\another_specific_source_file_from_a.ascx.cs">
      <DependentUpon>another_base_source_file_from_a.ascx</DependentUpon>
      <SubType>ASPXCodeBehind</SubType>
    </Compile>
    <Compile Include="PackageB\some_specific_source_filefrom_b.ascx.designer.cs">
      <DependentUpon>a_base_source_file_from_b.ascx</DependentUpon>
    </Compile>
    <Compile Include="a_source_file_without_dependencies.cs" />
    <Compile Include="PackageB\another_specific_source_file_from_b.ascx.cs">
      <DependentUpon>another_base_source_file_from_b.ascx</DependentUpon>
      <SubType>ASPXCodeBehind</SubType>
    </Compile>
    <Compile Include="PackageB\yet_another_specific_source_file_from_b.ascx.designer.cs">
      <DependentUpon>yet_another_base_source_file_from_b.ascx</DependentUpon>
    </Compile>
  </ItemGroup>
  <ItemGroup>
    <ProjectReference Include="..\another_project_folder\another_project.csproj">
      <Project>{1a47a1d3-0f02-5ab0-c42f-a3329e2ab021}</Project>
      <Name>another_project</Name>
    </ProjectReference>
    <ProjectReference Include="..\yet_another_project_folder\yet_another_project.csproj">
      <Project>{2b58b2e4-1a13-6bc1-d53a-b4329e2ab021}</Project>
      <Name>yet_another_project</Name>
    </ProjectReference>
  </ItemGroup>
  <Import Project="$(MSBuildBinPath)\Microsoft.CSharp.targets" />
  <Import Project="$(VSToolsPath)\WebApplications\Microsoft.WebApplication.targets" Condition="'$(VSToolsPath)' != ''" />
  <Import Project="$(MSBuildExtensionsPath32)\Microsoft\VisualStudio\v10.0\WebApplications\Microsoft.WebApplication.targets" Condition="false" />
</Project>
"""  # noqa


def get_fixture_data_path():
    """
    Returns the path to the test data folder
    """
    fixture_folder = Path(__file__).parent
    fixture_data_path = get_path_from_str(fixture_folder, "test_fixture_data_folder")
    return fixture_data_path


def get_path_from_str(prefix_path: Path, suffix_str: str):
    return prefix_path / Path(suffix_str)


def create_fixture_data_folder():
    """
    Creates a temporary folder for test data inside a root folder.
    Returns the root folder and the temporary folder in a tuple.
    """
    fixture_folder = get_fixture_data_path()
    fixture_folder.mkdir(parents=True, exist_ok=True)
    return fixture_folder


def remove_fixture_data_folder():
    """
    Removes the test data folder
    """
    fixture_folder = get_fixture_data_path()
    remove_path(fixture_folder)


def remove_path(path):
    shutil.rmtree(path, ignore_errors=True)


def create_test_data_folder(folder: str = None) -> Path:
    """
    Creates a temporary folder for test data inside the fixture test data root folder.
    Returns the test folder Path.
    """
    fixture_folder = get_fixture_data_path()
    if folder is None:
        test_folder = fixture_folder
    else:
        test_folder = fixture_folder / Path(folder)
    test_folder.mkdir(parents=True, exist_ok=True)
    return test_folder


def create_simple_project_in_folder(project: str, folder: str = None):
    """
    Creates a project in a given folder
    """
    result_folder = None
    project_folder = create_test_data_folder(folder)
    if project == "asp_net":
        result_folder = (
            make_asp_net_project_with_3_cs_files_and_package_reference_csproj(
                project_folder
            )
        )
    return result_folder


def make_asp_net_project_with_3_cs_files_and_package_reference_csproj(folder_path):
    project_files = ["Program01.cs", "Program02.cs", "Program03.cs"]
    return make_asp_net_project_with_package_reference_dependency_file_content(
        project_files, folder_path
    )


def make_asp_net_project_with_package_reference_dependency_file_content(
    csharp_files, folder_path
):
    csproj_file = "test.csproj"
    csproj_content = asp_net_package_reference_dependency_file_content

    return make_asp_net_project_with_empty_source_files(
        folder_path, csharp_files, csproj_content, csproj_file
    )


def make_asp_net_project_with_empty_source_files(
    folder_path, csharp_source_file_name_list, csproj_content, csproj_file
):
    csproj_file_path = folder_path / csproj_file
    csproj_file_path.touch()
    with open(csproj_file_path, "w", encoding="UTF-8") as file:
        file.write(csproj_content)
    for file in csharp_source_file_name_list:
        file_path = folder_path / file
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.touch(exist_ok=True)
    return folder_path


def make_simple_asp_net_project_with_3_nested_cs_files(folder_path=None):
    project_files = [
        "folder01/Program01.cs",
        "folder01/Program02.cs",
        "folder02/Program03.cs",
    ]
    return make_asp_net_project_with_package_reference_dependency_file_content(
        project_files, folder_path=folder_path
    )


def get_list_of_tech_stack_types(stacks):
    stack_type_list = []
    for stack_name, projects in stacks.items():
        number_of_projects = len(projects)
        stack_name_list = [
            stack_name,
        ]
        stack_type_list.extend(number_of_projects * stack_name_list)
    return stack_type_list


def make_asp_net_project_with_3_cs_files_and_reference_csproj(folder_path):
    project_files = ["Program01.cs", "Program02.cs", "Program03.cs"]
    return make_asp_net_project_with_reference_dependency_file_content(
        project_files, folder_path
    )


def make_asp_net_project_with_reference_dependency_file_content(
    csharp_files, folder_path
):
    csproj_file = "test.csproj"
    csproj_content = asp_net_reference_dependency_file_content

    return make_asp_net_project_with_empty_source_files(
        folder_path, csharp_files, csproj_content, csproj_file
    )


def make_asp_net_project_with_3_cs_files_and_project_reference_csproj(folder_path):
    project_files = ["Program01.cs", "Program02.cs", "Program03.cs"]
    return make_asp_net_project_with_project_reference_dependency_file_content(
        project_files, folder_path
    )


def make_asp_net_project_with_project_reference_dependency_file_content(
    csharp_files, folder_path
):
    csproj_file = "test.csproj"
    csproj_content = asp_net_project_reference_dependency_file_content

    return make_asp_net_project_with_empty_source_files(
        folder_path, csharp_files, csproj_content, csproj_file
    )


def get_empty_middleware_dispatcher():
    return MiddlewareDispatcher()


def get_asp_net_identifier():
    middleware = get_empty_middleware_dispatcher()
    return ASPNetIdentifierPlugin(middleware)


def get_null_context():
    return nullcontext()
