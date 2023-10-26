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

data_json_with_2_project = r"""
{
    "java >=8": [
        {
            "name": "fanout-fanin",
            "path": "../projetos/java-design-patterns/fanout-fanin/pom.xml",
            "dependencies": [
                {
                    "name": "org.junit.jupiter.junit-jupiter-engine",
                    "version": ""
                }
            ],
            "source_folders": [
                "../projetos/java-design-patterns/fanout-fanin"
            ],
            "source_files": [
                "../projetos/java-design-patterns/fanout-fanin/src/main/java/com/iluwatar/fanout/fanin/FanOutFanIn.java",
                "../projetos/java-design-patterns/fanout-fanin/src/main/java/com/iluwatar/fanout/fanin/Consumer.java",
                "../projetos/java-design-patterns/fanout-fanin/src/main/java/com/iluwatar/fanout/fanin/SquareNumberRequest.java",
                "../projetos/java-design-patterns/fanout-fanin/src/main/java/com/iluwatar/fanout/fanin/App.java",
                "../projetos/java-design-patterns/fanout-fanin/src/test/java/com/iluwatar/fanout/fanin/AppTest.java",
                "../projetos/java-design-patterns/fanout-fanin/src/test/java/com/iluwatar/fanout/fanin/SquareNumberRequestTest.java",
                "../projetos/java-design-patterns/fanout-fanin/src/test/java/com/iluwatar/fanout/fanin/FanOutFanInTest.java"
            ]
        },
        {
            "name": "circuit-breaker",
            "path": "../projetos/java-design-patterns/circuit-breaker/pom.xml",
            "dependencies": [
                {
                    "name": "org.junit.jupiter.junit-jupiter-engine",
                    "version": ""
                }
            ],
            "source_folders": [
                "../projetos/java-design-patterns/circuit-breaker"
            ],
            "source_files": [
                "../projetos/java-design-patterns/circuit-breaker/src/main/java/com/iluwatar/circuitbreaker/MonitoringService.java",
                "../projetos/java-design-patterns/circuit-breaker/src/main/java/com/iluwatar/circuitbreaker/DefaultCircuitBreaker.java",
                "../projetos/java-design-patterns/circuit-breaker/src/main/java/com/iluwatar/circuitbreaker/QuickRemoteService.java",
                "../projetos/java-design-patterns/circuit-breaker/src/main/java/com/iluwatar/circuitbreaker/App.java",
                "../projetos/java-design-patterns/circuit-breaker/src/main/java/com/iluwatar/circuitbreaker/CircuitBreaker.java",
                "../projetos/java-design-patterns/circuit-breaker/src/main/java/com/iluwatar/circuitbreaker/RemoteService.java",
                "../projetos/java-design-patterns/circuit-breaker/src/main/java/com/iluwatar/circuitbreaker/RemoteServiceException.java",
                "../projetos/java-design-patterns/circuit-breaker/src/main/java/com/iluwatar/circuitbreaker/State.java",
                "../projetos/java-design-patterns/circuit-breaker/src/main/java/com/iluwatar/circuitbreaker/DelayedRemoteService.java",
                "../projetos/java-design-patterns/circuit-breaker/src/test/java/com/iluwatar/circuitbreaker/DelayedRemoteServiceTest.java",
                "../projetos/java-design-patterns/circuit-breaker/src/test/java/com/iluwatar/circuitbreaker/AppTest.java",
                "../projetos/java-design-patterns/circuit-breaker/src/test/java/com/iluwatar/circuitbreaker/MonitoringServiceTest.java",
                "../projetos/java-design-patterns/circuit-breaker/src/test/java/com/iluwatar/circuitbreaker/DefaultCircuitBreakerTest.java"
            ]
        }
    ]
}
"""


def make_data_json_with_1_project(folder_path):
    project_files = {
        "data.json": data_json_with_1_project,
        "output.html": None,
    }
    return create_project(folder_path, project_files)


def make_data_json_with_2_projects(folder_path):
    project_files = {"data.json": data_json_with_2_project, "output.html": None}
    return create_project(folder_path, project_files)
