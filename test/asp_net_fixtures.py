from pathlib import Path
from test.base_fixtures import make_dependency

from cplighthouse.plugins.stack_identification.asp_net_identifier import (
    ASPNetIdentifierPlugin,
)

from .base_fixtures import create_project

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

csharp_simple_test_project_reference_dependency_file_content = r"""
<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <TargetFramework>net5.0</TargetFramework>
  </PropertyGroup>

  <ItemGroup>
    <PackageReference Include="Microsoft.NET.Test.Sdk" Version="16.8.0" />
    <packagereference Include="NUnit" Version="3.12.0"></packagereference>
    <packagereference Include="NUnit3TestAdapter" Version="3.17.0"></packagereference>
    <PackageReference Include="Microsoft.AspNetCore.TestHost" Version="5.0.0" />
    <PackageReference Include="Microsoft.EntityFrameworkCore.Tools"
                      Version="5.0.0"
                      PrivateAssets="All"
    />
    <PackageReference Include="Microsoft.EntityFrameworkCore.InMemory" Version="5.0.0" />
    <PackageReference Include="Microsoft.EntityFrameworkCore.SqlServer" Version="5.0.0" />
    <PackageReference Include="Microsoft.EntityFrameworkCore.Sqlite" Version="5.0.0" />
  </ItemGroup>

  <ItemGroup>
    <Service Include="{82a7f48d-3b50-4b1e-b82e-3ada8210c358}" />
    <ProjectReference Include="..\Localization.SqlLocalizer\Localization.SqlLocalizer.csproj" />
  </ItemGroup>

  <ItemGroup>
    <DotNetCliToolReference Include="Microsoft.VisualStudio.Web.CodeGeneration.Tools"
                             Version="2.0.4" />
  </ItemGroup>

  <ItemGroup>
    <None Update="LocalizationRecords.sqlite">
      <CopyToOutputDirectory>PreserveNewest</CopyToOutputDirectory>
    </None>
  </ItemGroup>

  </Project>
"""

nunit_single_test_case = r"""
  using NUnit.Framework;
  public class SimpleTest
  {
      [Test]
      public void AdditionTest()
      {
          // given
          int num1 = 3;
          int num2 = 7;

          // when
          int result = num1 + num2;

          // then
          Assert.AreEqual(10, result);
      }
  }
"""

nunit_one_regular_and_one_skipped_test = r"""
using NUnit.Framework;
public class SimpleTests
{
    [Test]
    public void Test1()
    {
        // given
        int a = 5;
        int b = 5;

        // when
        int result = a + b;

        // then
        Assert.AreEqual(10, result);
    }
    [Test, Ignore("This test is skipped.")]
    public void Test2()
    {
        int x = 10;
        int y = 20;
        Assert.AreEqual(30, x + y);
    }
}
"""


def make_asp_net_project_with_3_cs_files_and_package_reference_csproj(folder_path):
    project_files = {
        "test.csproj": asp_net_package_reference_dependency_file_content,
        "Program01.cs": None,
        "Program02.cs": None,
        "Program03.cs": None,
    }
    return create_project(folder_path, project_files)


def make_simple_asp_net_project_with_3_nested_cs_files(folder_path=None):
    project_files = {
        "test.csproj": asp_net_package_reference_dependency_file_content,
        "folder01/Program01.cs": None,
        "folder01/Program02.cs": None,
        "folder02/Program03.cs": None,
    }
    return create_project(folder_path, project_files)


def make_asp_net_project_with_3_cs_files_and_reference_csproj(folder_path):
    project_files = {
        "test.csproj": asp_net_reference_dependency_file_content,
        "Program01.cs": None,
        "Program02.cs": None,
        "Program03.cs": None,
    }
    return create_project(folder_path, project_files)


def make_asp_net_project_with_3_cs_files_and_project_reference_csproj(folder_path):
    project_files = {
        "test.csproj": asp_net_project_reference_dependency_file_content,
        "Program01.cs": None,
        "Program02.cs": None,
        "Program03.cs": None,
    }
    return create_project(folder_path, project_files)


def get_asp_net_identifier():
    return ASPNetIdentifierPlugin()


def make_asp_net_core_dependency():
    return make_dependency("NSwag.AspNetCore", "13.18.0")


def make_csharp_dependency():
    return make_dependency("Microsoft.CSharp")


def make_ckeditor_dependency():
    return make_dependency("CKEditor.NET", "3.6.6.2")


def make_another_project_dependency():
    return make_dependency("another_project")


def make_nunit_simple_test_project_with_one_tc(folder_path):
    csproj_path = "test.csproj"
    test_folder = Path("src") / "test"
    test_case_path = test_folder / "NUnitSimpleTest.cs"
    case_ignored_path = test_folder / "NUnitOneRegularAndOneSkippedTest.cs"
    test_case_str = str(test_case_path)
    case_ignored_str = str(case_ignored_path)
    project_files = {
        csproj_path: csharp_simple_test_project_reference_dependency_file_content,
        test_case_str: nunit_single_test_case,
        case_ignored_str: nunit_one_regular_and_one_skipped_test,
    }
    return create_project(folder_path, project_files)
