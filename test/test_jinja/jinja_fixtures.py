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

data_json_with_2_stacks = r"""{
    "angular >=6,^16": [
        {
            "name": "mean-angular6",
            "path": "../projetos/mean-stack-angular6-crud-example/package.json",
            "dependencies": [
                {
                    "name": "http-errors",
                    "version": "^1.6.3"
                },
                {
                    "name": "@angular/compiler-cli",
                    "version": "^6.0.0"
                },
                {
                    "name": "@angular/platform-browser-dynamic",
                    "version": "^6.0.0"
                },
                {
                    "name": "rxjs",
                    "version": "^6.0.0"
                },
                {
                    "name": "@types/node",
                    "version": "~8.9.4"
                },
                {
                    "name": "@angular-devkit/build-angular",
                    "version": "~0.6.1"
                },
                {
                    "name": "ts-node",
                    "version": "~5.0.1"
                },
                {
                    "name": "@angular/router",
                    "version": "^6.0.0"
                },
                {
                    "name": "@angular/cdk",
                    "version": "^6.0.0"
                },
                {
                    "name": "@angular/platform-browser",
                    "version": "^6.0.0"
                },
                {
                    "name": "codelyzer",
                    "version": "~4.2.1"
                },
                {
                    "name": "karma-jasmine",
                    "version": "^1.1.2"
                },
                {
                    "name": "tslint",
                    "version": "~5.9.1"
                },
                {
                    "name": "@angular/forms",
                    "version": "^6.0.0"
                },
                {
                    "name": "@angular/core",
                    "version": "^6.0.0"
                },
                {
                    "name": "mongoose",
                    "version": "^5.1.1"
                },
                {
                    "name": "@types/jasmine",
                    "version": "~2.8.6"
                },
                {
                    "name": "morgan",
                    "version": "^1.9.0"
                },
                {
                    "name": "express",
                    "version": "^4.16.3"
                },
                {
                    "name": "@angular/language-service",
                    "version": "^6.0.0"
                },
                {
                    "name": "@angular/common",
                    "version": "^6.0.0"
                },
                {
                    "name": "@angular/http",
                    "version": "^6.0.0"
                },
                {
                    "name": "body-parser",
                    "version": "^1.18.3"
                },
                {
                    "name": "@angular/material",
                    "version": "^6.0.2"
                },
                {
                    "name": "@types/jasminewd2",
                    "version": "~2.0.3"
                },
                {
                    "name": "protractor",
                    "version": "~5.3.0"
                },
                {
                    "name": "@angular/animations",
                    "version": "^6.0.0"
                },
                {
                    "name": "karma-coverage-istanbul-reporter",
                    "version": "~1.4.2"
                },
                {
                    "name": "karma-jasmine-html-reporter",
                    "version": "^0.2.2"
                },
                {
                    "name": "jasmine-core",
                    "version": "~2.99.1"
                },
                {
                    "name": "karma-chrome-launcher",
                    "version": "~2.2.0"
                }
            ],
            "source_folders": [
                "../projetos/mean-stack-angular6-crud-example/src",
                "../projetos/mean-stack-angular6-crud-example"
            ],
            "source_files": [
                "../projetos/mean-stack-angular6-crud-example/src/environments/environment.prod.ts",
                "../projetos/mean-stack-angular6-crud-example/src/environments/environment.ts",
                "../projetos/mean-stack-angular6-crud-example/src/polyfills.ts",
                "../projetos/mean-stack-angular6-crud-example/src/index.html",
                "../projetos/mean-stack-angular6-crud-example/src/main.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/api.service.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.component.html",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.component.css",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.component.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-detail/book-detail.component.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-detail/book-detail.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-detail/book-detail.component.html",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-detail/book-detail.component.css",
                "../projetos/mean-stack-angular6-crud-example/src/app/book/book.component.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book/book.component.html",
                "../projetos/mean-stack-angular6-crud-example/src/app/book/book.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book/book.component.css",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.module.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-edit/book-edit.component.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-edit/book-edit.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-edit/book-edit.component.html",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-edit/book-edit.component.css",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-create/book-create.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-create/book-create.component.html",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-create/book-create.component.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-create/book-create.component.css",
                "../projetos/mean-stack-angular6-crud-example/src/app/api.service.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/styles.css",
                "../projetos/mean-stack-angular6-crud-example/src/test.ts",
                "../projetos/mean-stack-angular6-crud-example/src/environments/environment.prod.ts",
                "../projetos/mean-stack-angular6-crud-example/src/environments/environment.ts",
                "../projetos/mean-stack-angular6-crud-example/src/polyfills.ts",
                "../projetos/mean-stack-angular6-crud-example/src/index.html",
                "../projetos/mean-stack-angular6-crud-example/src/main.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/api.service.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.component.html",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.component.css",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.component.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-detail/book-detail.component.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-detail/book-detail.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-detail/book-detail.component.html",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-detail/book-detail.component.css",
                "../projetos/mean-stack-angular6-crud-example/src/app/book/book.component.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book/book.component.html",
                "../projetos/mean-stack-angular6-crud-example/src/app/book/book.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book/book.component.css",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.module.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-edit/book-edit.component.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-edit/book-edit.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-edit/book-edit.component.html",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-edit/book-edit.component.css",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-create/book-create.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-create/book-create.component.html",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-create/book-create.component.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-create/book-create.component.css",
                "../projetos/mean-stack-angular6-crud-example/src/app/api.service.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/styles.css",
                "../projetos/mean-stack-angular6-crud-example/src/test.ts",
                "../projetos/mean-stack-angular6-crud-example/e2e/src/app.e2e-spec.ts",
                "../projetos/mean-stack-angular6-crud-example/e2e/src/app.po.ts"
            ]
        }
    ],
    "java >=8": [
        {
            "name": "com.springboot.demo",
            "path": "../projetos/Java/springboot-shiro/pom.xml",
            "dependencies": [
                {
                    "name": "org.springframework.boot.spring-boot-starter",
                    "version": ""
                },
                {
                    "name": "org.springframework.boot.spring-boot-starter-test",
                    "version": ""
                },
                {
                    "name": "org.springframework.boot.spring-boot-starter-web",
                    "version": ""
                },
                {
                    "name": "org.springframework.boot.spring-boot-starter-thymeleaf",
                    "version": ""
                },
                {
                    "name": "mysql.mysql-connector-java",
                    "version": ""
                },
                {
                    "name": "com.baomidou.mybatis-plus-boot-starter",
                    "version": "3.1.0"
                },
                {
                    "name": "com.baomidou.mybatis-plus-generator",
                    "version": "3.1.0"
                },
                {
                    "name": "org.apache.velocity.velocity",
                    "version": "1.7"
                },
                {
                    "name": "io.springfox.springfox-swagger2",
                    "version": "2.7.0"
                },
                {
                    "name": "io.springfox.springfox-swagger-ui",
                    "version": "2.7.0"
                },
                {
                    "name": "org.apache.shiro.shiro-spring",
                    "version": "1.4.0"
                },
                {
                    "name": "org.crazycake.shiro-redis",
                    "version": "2.4.2.1-RELEASE"
                },
                {
                    "name": "com.github.theborakompanioni.thymeleaf-extras-shiro",
                    "version": "2.0.0"
                },
                {
                    "name": "org.projectlombok.lombok",
                    "version": ""
                }
            ],
            "source_folders": [
                "../projetos/Java/springboot-shiro"
            ],
            "source_files": [
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/domain/QueryRequest.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/domain/ResponseBo.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/CodeGenerator.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/App.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/GeneratorUtils.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/Swagger2.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/MybatisPlusConfig.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/util/MD5Utils.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/auth/ShiroRealm.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/auth/ShiroConfig.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/mapper/SysUserMapper.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/mapper/SysRoleMapper.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/mapper/SysMenuMapper.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/mapper/SysUserRoleMapper.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/mapper/SysRoleMenuMapper.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/controller/LoginController.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/controller/SysRoleMenuController.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/controller/SessionController.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/controller/SysRoleController.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/controller/SysUserRoleController.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/controller/SysUserController.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/controller/SysMenuController.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/entity/SysRoleMenu.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/entity/SysUser.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/entity/SysRole.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/entity/SysMenu.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/entity/SysUserRole.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/service/SysMenuService.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/service/impl/SysUserServiceImpl.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/service/impl/SysRoleServiceImpl.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/service/impl/SysMenuServiceImpl.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/service/impl/SysUserRoleServiceImpl.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/service/impl/SysRoleMenuServiceImpl.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/service/SysUserService.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/service/SysUserRoleService.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/service/SysRoleMenuService.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/service/SysRoleService.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/DemoApplication.java",
                "../projetos/Java/springboot-shiro/src/test/java/com/springboot/demo/DemoApplicationTests.java",
                "../projetos/Java/springboot-shiro/.mvn/wrapper/MavenWrapperDownloader.java"
            ]
        }
    ]
}"""

data_json_with_2_stacks_and_nested_projects = r"""{
    "angular >=6,^16": [
        {
            "name": "mean-angular6",
            "path": "../projetos/mean-stack-angular6-crud-example/package.json",
            "dependencies": [
                {
                    "name": "@angular/platform-browser-dynamic",
                    "version": "^6.0.0"
                },
                {
                    "name": "typescript",
                    "version": "^2.7.2"
                },
                {
                    "name": "serve-favicon",
                    "version": "^2.5.0"
                },
                {
                    "name": "@angular/compiler",
                    "version": "^6.0.0"
                },
                {
                    "name": "karma-chrome-launcher",
                    "version": "~2.2.0"
                },
                {
                    "name": "tslint",
                    "version": "~5.9.1"
                },
                {
                    "name": "@angular/common",
                    "version": "^6.0.0"
                },
                {
                    "name": "karma-jasmine",
                    "version": "^1.1.2"
                },
                {
                    "name": "jasmine-core",
                    "version": "~2.99.1"
                },
                {
                    "name": "ts-node",
                    "version": "~5.0.1"
                },
                {
                    "name": "karma-jasmine-html-reporter",
                    "version": "^0.2.2"
                },
                {
                    "name": "@angular/http",
                    "version": "^6.0.0"
                },
                {
                    "name": "@angular/cli",
                    "version": "^6.0.0"
                },
                {
                    "name": "protractor",
                    "version": "~5.3.0"
                },
                {
                    "name": "codelyzer",
                    "version": "~4.2.1"
                },
                {
                    "name": "express",
                    "version": "^4.16.3"
                },
                {
                    "name": "@angular/platform-browser",
                    "version": "^6.0.0"
                },
                {
                    "name": "@angular/compiler-cli",
                    "version": "^6.0.0"
                },
                {
                    "name": "jasmine-spec-reporter",
                    "version": "~4.2.1"
                },
                {
                    "name": "@angular/material",
                    "version": "^6.0.2"
                },
                {
                    "name": "@angular-devkit/build-angular",
                    "version": "~0.6.1"
                },
                {
                    "name": "body-parser",
                    "version": "^1.18.3"
                },
                {
                    "name": "@types/node",
                    "version": "~8.9.4"
                },
                {
                    "name": "morgan",
                    "version": "^1.9.0"
                },
                {
                    "name": "@angular/cdk",
                    "version": "^6.0.0"
                },
                {
                    "name": "@angular/forms",
                    "version": "^6.0.0"
                },
                {
                    "name": "@angular/core",
                    "version": "^6.0.0"
                },
                {
                    "name": "mongoose",
                    "version": "^5.1.1"
                },
                {
                    "name": "@angular/language-service",
                    "version": "^6.0.0"
                },
                {
                    "name": "zone.js",
                    "version": "^0.8.26"
                },
                {
                    "name": "@types/jasminewd2",
                    "version": "~2.0.3"
                },
                {
                    "name": "@types/jasmine",
                    "version": "~2.8.6"
                },
                {
                    "name": "rxjs",
                    "version": "^6.0.0"
                },
                {
                    "name": "karma",
                    "version": "~1.7.1"
                },
                {
                    "name": "@angular/router",
                    "version": "^6.0.0"
                },
                {
                    "name": "@angular/animations",
                    "version": "^6.0.0"
                },
                {
                    "name": "core-js",
                    "version": "^2.5.4"
                },
                {
                    "name": "karma-coverage-istanbul-reporter",
                    "version": "~1.4.2"
                },
                {
                    "name": "http-errors",
                    "version": "^1.6.3"
                }
            ],
            "source_folders": [
                "../projetos/mean-stack-angular6-crud-example/src",
                "../projetos/mean-stack-angular6-crud-example"
            ],
            "source_files": [
                "../projetos/mean-stack-angular6-crud-example/src/environments/environment.prod.ts",
                "../projetos/mean-stack-angular6-crud-example/src/environments/environment.ts",
                "../projetos/mean-stack-angular6-crud-example/src/polyfills.ts",
                "../projetos/mean-stack-angular6-crud-example/src/index.html",
                "../projetos/mean-stack-angular6-crud-example/src/main.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/api.service.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.component.html",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.component.css",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.component.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-detail/book-detail.component.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-detail/book-detail.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-detail/book-detail.component.html",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-detail/book-detail.component.css",
                "../projetos/mean-stack-angular6-crud-example/src/app/book/book.component.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book/book.component.html",
                "../projetos/mean-stack-angular6-crud-example/src/app/book/book.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book/book.component.css",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.module.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-edit/book-edit.component.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-edit/book-edit.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-edit/book-edit.component.html",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-edit/book-edit.component.css",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-create/book-create.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-create/book-create.component.html",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-create/book-create.component.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-create/book-create.component.css",
                "../projetos/mean-stack-angular6-crud-example/src/app/api.service.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/styles.css",
                "../projetos/mean-stack-angular6-crud-example/src/test.ts",
                "../projetos/mean-stack-angular6-crud-example/src/environments/environment.prod.ts",
                "../projetos/mean-stack-angular6-crud-example/src/environments/environment.ts",
                "../projetos/mean-stack-angular6-crud-example/src/polyfills.ts",
                "../projetos/mean-stack-angular6-crud-example/src/index.html",
                "../projetos/mean-stack-angular6-crud-example/src/main.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/api.service.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.component.html",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.component.css",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.component.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-detail/book-detail.component.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-detail/book-detail.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-detail/book-detail.component.html",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-detail/book-detail.component.css",
                "../projetos/mean-stack-angular6-crud-example/src/app/book/book.component.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book/book.component.html",
                "../projetos/mean-stack-angular6-crud-example/src/app/book/book.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book/book.component.css",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.module.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-edit/book-edit.component.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-edit/book-edit.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-edit/book-edit.component.html",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-edit/book-edit.component.css",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-create/book-create.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-create/book-create.component.html",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-create/book-create.component.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/book-create/book-create.component.css",
                "../projetos/mean-stack-angular6-crud-example/src/app/api.service.spec.ts",
                "../projetos/mean-stack-angular6-crud-example/src/styles.css",
                "../projetos/mean-stack-angular6-crud-example/src/test.ts",
                "../projetos/mean-stack-angular6-crud-example/e2e/src/app.e2e-spec.ts",
                "../projetos/mean-stack-angular6-crud-example/e2e/src/app.po.ts"
            ]
        },
        {
            "name": "angular12-crud",
            "path": "../projetos/angular-12-crud/package.json",
            "dependencies": [
                {
                    "name": "@angular/platform-browser-dynamic",
                    "version": "~12.0.2"
                },
                {
                    "name": "karma-jasmine-html-reporter",
                    "version": "^1.5.0"
                },
                {
                    "name": "@angular/compiler",
                    "version": "~12.0.2"
                },
                {
                    "name": "@angular/common",
                    "version": "~12.0.2"
                },
                {
                    "name": "typescript",
                    "version": "~4.2.3"
                },
                {
                    "name": "zone.js",
                    "version": "~0.11.4"
                },
                {
                    "name": "@angular/forms",
                    "version": "~12.0.2"
                },
                {
                    "name": "@angular/core",
                    "version": "~12.0.2"
                },
                {
                    "name": "@angular-devkit/build-angular",
                    "version": "~12.0.2"
                },
                {
                    "name": "@angular/cli",
                    "version": "~12.0.2"
                },
                {
                    "name": "rxjs",
                    "version": "~6.6.0"
                },
                {
                    "name": "@types/node",
                    "version": "^12.11.1"
                },
                {
                    "name": "tslib",
                    "version": "^2.1.0"
                },
                {
                    "name": "karma-chrome-launcher",
                    "version": "~3.1.0"
                },
                {
                    "name": "jasmine-core",
                    "version": "~3.7.0"
                },
                {
                    "name": "@angular/platform-browser",
                    "version": "~12.0.2"
                },
                {
                    "name": "karma-coverage",
                    "version": "~2.0.3"
                },
                {
                    "name": "karma-jasmine",
                    "version": "~4.0.0"
                },
                {
                    "name": "@angular/compiler-cli",
                    "version": "~12.0.2"
                },
                {
                    "name": "@types/jasmine",
                    "version": "~3.6.0"
                },
                {
                    "name": "@angular/router",
                    "version": "~12.0.2"
                },
                {
                    "name": "@angular/animations",
                    "version": "~12.0.2"
                },
                {
                    "name": "karma",
                    "version": "~6.3.0"
                }
            ],
            "source_folders": [
                "../projetos/angular-12-crud/src"
            ],
            "source_files": [
                "../projetos/angular-12-crud/src/environments/environment.prod.ts",
                "../projetos/angular-12-crud/src/environments/environment.ts",
                "../projetos/angular-12-crud/src/polyfills.ts",
                "../projetos/angular-12-crud/src/index.html",
                "../projetos/angular-12-crud/src/main.ts",
                "../projetos/angular-12-crud/src/app/app.component.html",
                "../projetos/angular-12-crud/src/app/components/tutorials-list/tutorials-list.component.css",
                "../projetos/angular-12-crud/src/app/components/tutorials-list/tutorials-list.component.spec.ts",
                "../projetos/angular-12-crud/src/app/components/tutorials-list/tutorials-list.component.html",
                "../projetos/angular-12-crud/src/app/components/tutorials-list/tutorials-list.component.ts",
                "../projetos/angular-12-crud/src/app/components/tutorial-details/tutorial-details.component.spec.ts",
                "../projetos/angular-12-crud/src/app/components/tutorial-details/tutorial-details.component.html",
                "../projetos/angular-12-crud/src/app/components/tutorial-details/tutorial-details.component.ts",
                "../projetos/angular-12-crud/src/app/components/tutorial-details/tutorial-details.component.css",
                "../projetos/angular-12-crud/src/app/components/add-tutorial/add-tutorial.component.html",
                "../projetos/angular-12-crud/src/app/components/add-tutorial/add-tutorial.component.spec.ts",
                "../projetos/angular-12-crud/src/app/components/add-tutorial/add-tutorial.component.css",
                "../projetos/angular-12-crud/src/app/components/add-tutorial/add-tutorial.component.ts",
                "../projetos/angular-12-crud/src/app/app.component.css",
                "../projetos/angular-12-crud/src/app/app-routing.module.ts",
                "../projetos/angular-12-crud/src/app/models/tutorial.model.spec.ts",
                "../projetos/angular-12-crud/src/app/models/tutorial.model.ts",
                "../projetos/angular-12-crud/src/app/app.component.spec.ts",
                "../projetos/angular-12-crud/src/app/services/tutorial.service.spec.ts",
                "../projetos/angular-12-crud/src/app/services/tutorial.service.ts",
                "../projetos/angular-12-crud/src/app/app.component.ts",
                "../projetos/angular-12-crud/src/app/app.module.ts",
                "../projetos/angular-12-crud/src/styles.css",
                "../projetos/angular-12-crud/src/test.ts"
            ]
        }
    ],
    "java >=8": [
        {
            "name": "com.springboot.demo",
            "path": "../projetos/Java/springboot-shiro/pom.xml",
            "dependencies": [
                {
                    "name": "org.springframework.boot.spring-boot-starter",
                    "version": ""
                },
                {
                    "name": "org.springframework.boot.spring-boot-starter-test",
                    "version": ""
                },
                {
                    "name": "org.springframework.boot.spring-boot-starter-web",
                    "version": ""
                },
                {
                    "name": "org.springframework.boot.spring-boot-starter-thymeleaf",
                    "version": ""
                },
                {
                    "name": "mysql.mysql-connector-java",
                    "version": ""
                },
                {
                    "name": "com.baomidou.mybatis-plus-boot-starter",
                    "version": "3.1.0"
                },
                {
                    "name": "com.baomidou.mybatis-plus-generator",
                    "version": "3.1.0"
                },
                {
                    "name": "org.apache.velocity.velocity",
                    "version": "1.7"
                },
                {
                    "name": "io.springfox.springfox-swagger2",
                    "version": "2.7.0"
                },
                {
                    "name": "io.springfox.springfox-swagger-ui",
                    "version": "2.7.0"
                },
                {
                    "name": "org.apache.shiro.shiro-spring",
                    "version": "1.4.0"
                },
                {
                    "name": "org.crazycake.shiro-redis",
                    "version": "2.4.2.1-RELEASE"
                },
                {
                    "name": "com.github.theborakompanioni.thymeleaf-extras-shiro",
                    "version": "2.0.0"
                },
                {
                    "name": "org.projectlombok.lombok",
                    "version": ""
                }
            ],
            "source_folders": [
                "../projetos/Java/springboot-shiro"
            ],
            "source_files": [
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/domain/QueryRequest.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/domain/ResponseBo.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/CodeGenerator.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/App.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/GeneratorUtils.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/Swagger2.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/MybatisPlusConfig.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/util/MD5Utils.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/auth/ShiroRealm.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/auth/ShiroConfig.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/mapper/SysUserMapper.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/mapper/SysRoleMapper.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/mapper/SysMenuMapper.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/mapper/SysUserRoleMapper.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/mapper/SysRoleMenuMapper.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/controller/LoginController.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/controller/SysRoleMenuController.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/controller/SessionController.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/controller/SysRoleController.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/controller/SysUserRoleController.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/controller/SysUserController.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/controller/SysMenuController.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/entity/SysRoleMenu.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/entity/SysUser.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/entity/SysRole.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/entity/SysMenu.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/entity/SysUserRole.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/service/SysMenuService.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/service/impl/SysUserServiceImpl.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/service/impl/SysRoleServiceImpl.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/service/impl/SysMenuServiceImpl.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/service/impl/SysUserRoleServiceImpl.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/service/impl/SysRoleMenuServiceImpl.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/service/SysUserService.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/service/SysUserRoleService.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/service/SysRoleMenuService.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/sys/service/SysRoleService.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/DemoApplication.java",
                "../projetos/Java/springboot-shiro/src/test/java/com/springboot/demo/DemoApplicationTests.java",
                "../projetos/Java/springboot-shiro/.mvn/wrapper/MavenWrapperDownloader.java"
            ]
        },
        {
            "name": "org.seckill.seckill",
            "path": "../projetos/Java/seckill/pom.xml",
            "dependencies": [
                {
                    "name": "junit.junit",
                    "version": "4.11"
                },
                {
                    "name": "org.slf4j.slf4j-api",
                    "version": "1.7.12"
                },
                {
                    "name": "ch.qos.logback.logback-core",
                    "version": "1.1.1"
                },
                {
                    "name": "ch.qos.logback.logback-classic",
                    "version": "1.1.1"
                },
                {
                    "name": "mysql.mysql-connector-java",
                    "version": "5.1.35"
                },
                {
                    "name": "c3p0.c3p0",
                    "version": "0.9.1.2"
                },
                {
                    "name": "org.mybatis.mybatis",
                    "version": "3.3.0"
                },
                {
                    "name": "org.mybatis.mybatis-spring",
                    "version": "1.2.3"
                },
                {
                    "name": "taglibs.standard",
                    "version": "1.1.2"
                },
                {
                    "name": "jstl.jstl",
                    "version": "1.2"
                },
                {
                    "name": "com.fasterxml.jackson.core.jackson-databind",
                    "version": "2.9.10.1"
                },
                {
                    "name": "javax.servlet.javax.servlet-api",
                    "version": "3.1.0"
                },
                {
                    "name": "org.springframework.spring-core",
                    "version": "4.1.7.RELEASE"
                },
                {
                    "name": "org.springframework.spring-beans",
                    "version": "4.1.7.RELEASE"
                },
                {
                    "name": "org.springframework.spring-context",
                    "version": "4.1.7.RELEASE"
                },
                {
                    "name": "org.springframework.spring-jdbc",
                    "version": "4.1.7.RELEASE"
                },
                {
                    "name": "org.springframework.spring-tx",
                    "version": "4.1.7.RELEASE"
                },
                {
                    "name": "org.springframework.spring-web",
                    "version": "4.1.7.RELEASE"
                },
                {
                    "name": "org.springframework.spring-webmvc",
                    "version": "4.1.7.RELEASE"
                },
                {
                    "name": "org.springframework.spring-test",
                    "version": "4.1.7.RELEASE"
                }
            ],
            "source_folders": [
                "../projetos/Java/seckill"
            ],
            "source_files": [
                "../projetos/Java/seckill/src/main/java/org/seckill/enums/SeckillStatEnum.java",
                "../projetos/Java/seckill/src/main/java/org/seckill/web/SeckillController.java",
                "../projetos/Java/seckill/src/main/java/org/seckill/dto/SeckillExecutionRsp.java",
                "../projetos/Java/seckill/src/main/java/org/seckill/dto/SeckillResult.java",
                "../projetos/Java/seckill/src/main/java/org/seckill/dto/ExposerRsp.java",
                "../projetos/Java/seckill/src/main/java/org/seckill/exception/RepeatKillException.java",
                "../projetos/Java/seckill/src/main/java/org/seckill/exception/SeckillCloseException.java",
                "../projetos/Java/seckill/src/main/java/org/seckill/exception/SeckillException.java",
                "../projetos/Java/seckill/src/main/java/org/seckill/dao/SuccessKilledDao.java",
                "../projetos/Java/seckill/src/main/java/org/seckill/dao/SeckillDao.java",
                "../projetos/Java/seckill/src/main/java/org/seckill/entity/Seckill.java",
                "../projetos/Java/seckill/src/main/java/org/seckill/entity/SuccessKilled.java",
                "../projetos/Java/seckill/src/main/java/org/seckill/service/impl/SeckillServiceImpl.java",
                "../projetos/Java/seckill/src/main/java/org/seckill/service/SeckillService.java",
                "../projetos/Java/seckill/src/test/java/org/seckill/dao/SeckillDaoTest.java",
                "../projetos/Java/seckill/src/test/java/org/seckill/dao/SuccessKilledDaoTest.java",
                "../projetos/Java/seckill/src/test/java/org/seckill/service/SeckillServiceTest.java"
            ]
        }
    ]
}"""


def make_data_json_with_1_project(folder_path):
    project_files = {
        "data.json": data_json_with_1_project,
        "output.html": None,
    }
    return create_project(folder_path, project_files)


def make_data_json_with_2_projects(folder_path):
    project_files = {"data.json": data_json_with_2_project, "output.html": None}
    return create_project(folder_path, project_files)


def make_data_json_with_2_stacks(folder_path):
    project_files = {"data.json": data_json_with_2_stacks, "output.html": None}
    return create_project(folder_path, project_files)


def make_data_json_with_2_stacks_and_nested_projects(folder_path):
    project_files = {
        "data.json": data_json_with_2_stacks_and_nested_projects,
        "output.html": None,
    }
    return create_project(folder_path, project_files)
