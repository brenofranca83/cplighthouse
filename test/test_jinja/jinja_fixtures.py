from pathlib import Path

from cplighthouse.core.abstract_layer import (
    Challenge,
    ChallengeInstance,
    Location,
    ProjectData,
    ProjectMetadata,
    ProjectReport,
    ProjectType,
)

project_metadata_with_1_project = {
    "java >=8": [
        {
            "name": "Java Project",
            "path": Path("../projetos/Java/springboot-shiro/pom.xml"),
            "dependencies": [
                {
                    "name": "org.springframework.boot.spring-boot-starter",
                    "version": "3.1.0",
                },
                {"name": "Java.spring-boot-starter-test", "version": "5.0.1"},
                {"name": "Java.spring-boot-starter-web", "version": "1.1.2"},
                {"name": "Java.spring-boot-starter-thymeleaf", "version": "3.4.0"},
            ],
            "source_folders": [Path("../projetos/Java/springboot-shiro")],
            "source_files": [
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/domain/QueryRequest.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/domain/ResponseBo.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/CodeGenerator.java"
                ),
            ],
        }
    ]
}

project_metadata_with_2_projects_with_the_same_name = {
    "java >=8": [
        {
            "name": "Java Project",
            "path": Path("../projetos/Java/springboot-shiro/pom.xml"),
            "dependencies": [
                {
                    "name": "org.springframework.boot.spring-boot-starter",
                    "version": "3.1.0",
                },
                {"name": "Java.spring-boot-starter-test", "version": "5.0.1"},
                {"name": "Java.spring-boot-starter-web", "version": "1.1.2"},
                {"name": "Java.spring-boot-starter-thymeleaf", "version": "3.4.0"},
            ],
            "source_folders": [Path("../projetos/Java/springboot-shiro")],
            "source_files": [
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/domain/QueryRequest.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/domain/ResponseBo.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/CodeGenerator.java"
                ),
            ],
        },
        {
            "name": "Java Project",
            "path": Path("../projetos/Java/springboot-shiro/teste/pom.xml"),
            "dependencies": [
                {
                    "name": "org.springframework.boot.spring-boot-starter",
                    "version": "3.1.0",
                },
                {"name": "Java.spring-boot-starter-web", "version": "1.1.2"},
                {"name": "Java.spring-boot-starter-thymeleaf", "version": "3.4.0"},
            ],
            "source_folders": [Path("../projetos/Java/springboot-shiro/teste/src")],
            "source_files": [
                Path(
                    "../projetos/Java/springboot-shiro/teste/src/main/java/com/springboot/demo/common/domain/Response.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/teste/src/main/java/com/springboot/demo/common/config/generatir/Generator.java"
                ),
            ],
        },
    ]
}

project_metadata_with_2_project = {
    "java >=8": [
        {
            "name": "fanout-fanin",
            "path": Path("../projetos/java-design-patterns/fanout-fanin/pom.xml"),
            "dependencies": [
                {"name": "org.junit.jupiter.junit-jupiter-engine", "version": ""}
            ],
            "source_folders": [Path("../projetos/java-design-patterns/fanout-fanin")],
            "source_files": [
                Path(
                    "../projetos/java-design-patterns/fanout-fanin/src/main/java/com/iluwatar/fanout/fanin/FanOutFanIn.java"
                ),
                Path(
                    "../projetos/java-design-patterns/fanout-fanin/src/main/java/com/iluwatar/fanout/fanin/Consumer.java"
                ),
                Path(
                    "../projetos/java-design-patterns/fanout-fanin/src/main/java/com/iluwatar/fanout/fanin/SquareNumberRequest.java"
                ),
                Path(
                    "../projetos/java-design-patterns/fanout-fanin/src/main/java/com/iluwatar/fanout/fanin/App.java"
                ),
            ],
        },
        {
            "name": "circuit-breaker",
            "path": Path("../projetos/java-design-patterns/circuit-breaker/pom.xml"),
            "dependencies": [
                {"name": "org.junit.jupiter.junit-jupiter-engine", "version": ""}
            ],
            "source_folders": [
                Path("../projetos/java-design-patterns/circuit-breaker")
            ],
            "source_files": [
                Path(
                    "../projetos/java-design-patterns/circuit-breaker/src/main/java/com/iluwatar/circuitbreaker/MonitoringService.java"
                ),
                Path(
                    "../projetos/java-design-patterns/circuit-breaker/src/main/java/com/iluwatar/circuitbreaker/DefaultCircuitBreaker.java"
                ),
                Path(
                    "../projetos/java-design-patterns/circuit-breaker/src/main/java/com/iluwatar/circuitbreaker/QuickRemoteService.java"
                ),
                Path(
                    "../projetos/java-design-patterns/circuit-breaker/src/main/java/com/iluwatar/circuitbreaker/App.java"
                ),
                Path(
                    "../projetos/java-design-patterns/circuit-breaker/src/main/java/com/iluwatar/circuitbreaker/CircuitBreaker.java"
                ),
            ],
        },
    ]
}

project_metadata_with_2_stacks = {
    "angular >=6,^16": [
        {
            "name": "mean-angular6",
            "path": Path("../projetos/mean-stack-angular6-crud-example/package.json"),
            "dependencies": [
                {"name": "http-errors", "version": "^1.6.3"},
                {"name": "@angular/compiler-cli", "version": "^6.0.0"},
                {"name": "@angular/platform-browser-dynamic", "version": "^6.0.0"},
                {"name": "rxjs", "version": "^6.0.0"},
                {"name": "@types/node", "version": "~8.9.4"},
                {"name": "@angular-devkit/build-angular", "version": "~0.6.1"},
            ],
            "source_folders": [Path("../projetos/mean-stack-angular6-crud-example")],
            "source_files": [
                Path(
                    "../projetos/mean-stack-angular6-crud-example/src/environments/environment.prod.ts"
                ),
                Path(
                    "../projetos/mean-stack-angular6-crud-example/src/environments/environment.ts"
                ),
                Path("../projetos/mean-stack-angular6-crud-example/src/polyfills.ts"),
                Path("../projetos/mean-stack-angular6-crud-example/src/index.html"),
                Path("../projetos/mean-stack-angular6-crud-example/src/main.ts"),
                Path(
                    "../projetos/mean-stack-angular6-crud-example/src/app/api.service.ts"
                ),
                Path(
                    "../projetos/mean-stack-angular6-crud-example/src/app/app.component.html"
                ),
                Path(
                    "../projetos/mean-stack-angular6-crud-example/src/app/app.component.css"
                ),
            ],
        }
    ],
    "java >=8": [
        {
            "name": "com.springboot.demo",
            "path": Path("../projetos/Java/springboot-shiro/pom.xml"),
            "dependencies": [
                {"name": "org.springframework.boot.spring-boot-starter", "version": ""},
                {
                    "name": "org.springframework.boot.spring-boot-starter-test",
                    "version": "",
                },
                {
                    "name": "org.springframework.boot.spring-boot-starter-web",
                    "version": "",
                },
            ],
            "source_folders": [Path("../projetos/Java/springboot-shiro")],
            "source_files": [
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/domain/QueryRequest.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/domain/ResponseBo.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/CodeGenerator.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/App.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/GeneratorUtils.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/Swagger2.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/MybatisPlusConfig.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/util/MD5Utils.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/auth/ShiroRealm.java"
                ),
            ],
        }
    ],
}

project_metadata_with_2_stacks_and_nested_projects = {
    "angular >=6,^16": [
        {
            "name": "mean-angular6",
            "path": Path("../projetos/mean-stack-angular6-crud-example/package.json"),
            "dependencies": [
                {"name": "@angular/platform-browser-dynamic", "version": "^6.0.0"},
                {"name": "typescript", "version": "^2.7.2"},
                {"name": "serve-favicon", "version": "^2.5.0"},
                {"name": "@angular/compiler", "version": "^6.0.0"},
                {"name": "karma-chrome-launcher", "version": "~2.2.0"},
                {"name": "tslint", "version": "~5.9.1"},
                {"name": "@angular/common", "version": "^6.0.0"},
                {"name": "karma-jasmine", "version": "^1.1.2"},
                {"name": "jasmine-core", "version": "~2.99.1"},
                {"name": "ts-node", "version": "~5.0.1"},
                {"name": "karma-jasmine-html-reporter", "version": "^0.2.2"},
                {"name": "@angular/http", "version": "^6.0.0"},
                {"name": "@angular/cli", "version": "^6.0.0"},
                {"name": "protractor", "version": "~5.3.0"},
                {"name": "codelyzer", "version": "~4.2.1"},
                {"name": "express", "version": "^4.16.3"},
                {"name": "@angular/platform-browser", "version": "^6.0.0"},
                {"name": "@angular/compiler-cli", "version": "^6.0.0"},
                {"name": "jasmine-spec-reporter", "version": "~4.2.1"},
                {"name": "@angular/material", "version": "^6.0.2"},
                {"name": "@angular-devkit/build-angular", "version": "~0.6.1"},
                {"name": "body-parser", "version": "^1.18.3"},
                {"name": "@types/node", "version": "~8.9.4"},
                {"name": "morgan", "version": "^1.9.0"},
                {"name": "@angular/cdk", "version": "^6.0.0"},
                {"name": "@angular/forms", "version": "^6.0.0"},
                {"name": "@angular/core", "version": "^6.0.0"},
                {"name": "mongoose", "version": "^5.1.1"},
                {"name": "@angular/language-service", "version": "^6.0.0"},
                {"name": "zone.js", "version": "^0.8.26"},
            ],
            "source_folders": [
                Path("../projetos/mean-stack-angular6-crud-example/e2e"),
                Path("../projetos/mean-stack-angular6-crud-example/src"),
            ],
            "source_files": [
                Path(
                    "../projetos/mean-stack-angular6-crud-example/src/environments/environment.prod.ts"
                ),
                Path(
                    "../projetos/mean-stack-angular6-crud-example/src/environments/environment.ts"
                ),
                Path("../projetos/mean-stack-angular6-crud-example/src/polyfills.ts"),
                Path("../projetos/mean-stack-angular6-crud-example/src/index.html"),
                Path("../projetos/mean-stack-angular6-crud-example/src/main.ts"),
                Path("../projetos/mean-stack-angular6-crud-example/e2e/home.html"),
                Path("../projetos/mean-stack-angular6-crud-example/e2e/style.css"),
            ],
        },
        {
            "name": "angular12-crud",
            "path": Path("../projetos/angular-12-crud/package.json"),
            "dependencies": [
                {"name": "@angular/platform-browser-dynamic", "version": "~12.0.2"},
                {"name": "karma-jasmine-html-reporter", "version": "^1.5.0"},
                {"name": "@angular/compiler", "version": "~12.0.2"},
                {"name": "@angular/common", "version": "~12.0.2"},
                {"name": "typescript", "version": "~4.2.3"},
                {"name": "zone.js", "version": "~0.11.4"},
                {"name": "@angular/forms", "version": "~12.0.2"},
                {"name": "@angular/core", "version": "~12.0.2"},
                {"name": "@angular-devkit/build-angular", "version": "~12.0.2"},
                {"name": "@angular/cli", "version": "~12.0.2"},
                {"name": "rxjs", "version": "~6.6.0"},
                {"name": "@types/node", "version": "^12.11.1"},
                {"name": "tslib", "version": "^2.1.0"},
                {"name": "karma-chrome-launcher", "version": "~3.1.0"},
            ],
            "source_folders": [Path("../projetos/angular-12-crud/src")],
            "source_files": [
                Path(
                    "../projetos/angular-12-crud/src/environments/environment.prod.ts"
                ),
                Path("../projetos/angular-12-crud/src/environments/environment.ts"),
                Path("../projetos/angular-12-crud/src/polyfills.ts"),
                Path("../projetos/angular-12-crud/src/index.html"),
                Path("../projetos/angular-12-crud/src/main.ts"),
            ],
        },
    ],
    "java >=8": [
        {
            "name": "com.springboot.demo",
            "path": Path("../projetos/Java/springboot-shiro/pom.xml"),
            "dependencies": [
                {"name": "org.springframework.boot.spring-boot-starter", "version": ""},
                {
                    "name": "org.springframework.boot.spring-boot-starter-test",
                    "version": "",
                },
                {
                    "name": "org.springframework.boot.spring-boot-starter-web",
                    "version": "",
                },
                {
                    "name": "org.springframework.boot.spring-boot-starter-thymeleaf",
                    "version": "",
                },
                {"name": "mysql.mysql-connector-java", "version": ""},
                {"name": "com.baomidou.mybatis-plus-boot-starter", "version": "3.1.0"},
                {"name": "com.baomidou.mybatis-plus-generator", "version": "3.1.0"},
                {"name": "org.apache.velocity.velocity", "version": "1.7"},
                {"name": "io.springfox.springfox-swagger2", "version": "2.7.0"},
                {"name": "io.springfox.springfox-swagger-ui", "version": "2.7.0"},
            ],
            "source_folders": [Path("../projetos/Java/springboot-shiro")],
            "source_files": [
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/domain/QueryRequest.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/domain/ResponseBo.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/CodeGenerator.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/App.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/GeneratorUtils.java"
                ),
            ],
        },
        {
            "name": "org.seckill.seckill",
            "path": Path("../projetos/Java/seckill/pom.xml"),
            "dependencies": [
                {"name": "junit.junit", "version": "4.11"},
                {"name": "org.slf4j.slf4j-api", "version": "1.7.12"},
                {"name": "ch.qos.logback.logback-core", "version": "1.1.1"},
                {"name": "ch.qos.logback.logback-classic", "version": "1.1.1"},
                {"name": "mysql.mysql-connector-java", "version": "5.1.35"},
                {"name": "c3p0.c3p0", "version": "0.9.1.2"},
                {"name": "org.mybatis.mybatis", "version": "3.3.0"},
                {"name": "org.mybatis.mybatis-spring", "version": "1.2.3"},
                {"name": "taglibs.standard", "version": "1.1.2"},
                {"name": "jstl.jstl", "version": "1.2"},
                {
                    "name": "com.fasterxml.jackson.core.jackson-databind",
                    "version": "2.9.10.1",
                },
                {"name": "javax.servlet.javax.servlet-api", "version": "3.1.0"},
                {"name": "org.springframework.spring-core", "version": "4.1.7.RELEASE"},
                {
                    "name": "org.springframework.spring-beans",
                    "version": "4.1.7.RELEASE",
                },
                {
                    "name": "org.springframework.spring-context",
                    "version": "4.1.7.RELEASE",
                },
                {"name": "org.springframework.spring-jdbc", "version": "4.1.7.RELEASE"},
                {"name": "org.springframework.spring-tx", "version": "4.1.7.RELEASE"},
                {"name": "org.springframework.spring-web", "version": "4.1.7.RELEASE"},
                {
                    "name": "org.springframework.spring-webmvc",
                    "version": "4.1.7.RELEASE",
                },
                {"name": "org.springframework.spring-test", "version": "4.1.7.RELEASE"},
            ],
            "source_folders": [Path("../projetos/Java/seckill")],
            "source_files": [
                Path(
                    "../projetos/Java/seckill/src/main/java/org/seckill/enums/SeckillStatEnum.java"
                ),
                Path(
                    "../projetos/Java/seckill/src/main/java/org/seckill/web/SeckillController.java"
                ),
                Path(
                    "../projetos/Java/seckill/src/main/java/org/seckill/dto/SeckillExecutionRsp.java"
                ),
                Path(
                    "../projetos/Java/seckill/src/main/java/org/seckill/dto/SeckillResult.java"
                ),
                Path(
                    "../projetos/Java/seckill/src/main/java/org/seckill/dto/ExposerRsp.java"
                ),
                Path(
                    "../projetos/Java/seckill/src/main/java/org/seckill/exception/RepeatKillException.java"
                ),
                Path(
                    "../projetos/Java/seckill/src/main/java/org/seckill/exception/SeckillCloseException.java"
                ),
                Path(
                    "../projetos/Java/seckill/src/main/java/org/seckill/exception/SeckillException.java"
                ),
                Path(
                    "../projetos/Java/seckill/src/main/java/org/seckill/dao/SuccessKilledDao.java"
                ),
                Path(
                    "../projetos/Java/seckill/src/main/java/org/seckill/dao/SeckillDao.java"
                ),
                Path(
                    "../projetos/Java/seckill/src/main/java/org/seckill/entity/Seckill.java"
                ),
                Path(
                    "../projetos/Java/seckill/src/main/java/org/seckill/entity/SuccessKilled.java"
                ),
                Path(
                    "../projetos/Java/seckill/src/main/java/org/seckill/service/impl/SeckillServiceImpl.java"
                ),
                Path(
                    "../projetos/Java/seckill/src/main/java/org/seckill/service/SeckillService.java"
                ),
                Path(
                    "../projetos/Java/seckill/src/test/java/org/seckill/dao/SeckillDaoTest.java"
                ),
                Path(
                    "../projetos/Java/seckill/src/test/java/org/seckill/dao/SuccessKilledDaoTest.java"
                ),
                Path(
                    "../projetos/Java/seckill/src/test/java/org/seckill/service/SeckillServiceTest.java"
                ),
            ],
        },
    ],
}


project_metadata_with_3_stacks = {
    "angular >=6,^16": [
        {
            "name": "mean-angular6",
            "path": Path("../projetos/mean-stack-angular6-crud-example/package.json"),
            "dependencies": [
                {"name": "@types/jasmine", "version": "~2.8.6"},
                {"name": "morgan", "version": "^1.9.0"},
                {"name": "express", "version": "^4.16.3"},
                {"name": "mongoose", "version": "^5.1.1"},
                {"name": "zone.js", "version": "^0.8.26"},
                {"name": "@angular/compiler", "version": "^6.0.0"},
                {"name": "@angular/platform-browser", "version": "^6.0.0"},
                {"name": "rxjs", "version": "^6.0.0"},
                {"name": "@angular/http", "version": "^6.0.0"},
                {"name": "@angular/animations", "version": "^6.0.0"},
                {"name": "karma-chrome-launcher", "version": "~2.2.0"},
                {"name": "@angular/router", "version": "^6.0.0"},
                {"name": "@angular/platform-browser-dynamic", "version": "^6.0.0"},
            ],
            "source_folders": [
                Path("../projetos/mean-stack-angular6-crud-example/src")
            ],
            "source_files": [
                Path(
                    "../projetos/mean-stack-angular6-crud-example/src/environments/environment.prod.ts"
                ),
                Path(
                    "../projetos/mean-stack-angular6-crud-example/src/environments/environment.ts"
                ),
                Path("../projetos/mean-stack-angular6-crud-example/src/polyfills.ts"),
                Path("../projetos/mean-stack-angular6-crud-example/src/index.html"),
                Path("../projetos/mean-stack-angular6-crud-example/src/main.ts"),
                Path(
                    "../projetos/mean-stack-angular6-crud-example/src/app/api.service.ts"
                ),
                Path(
                    "../projetos/mean-stack-angular6-crud-example/src/app/app.component.html"
                ),
                Path(
                    "../projetos/mean-stack-angular6-crud-example/src/app/app.component.css"
                ),
                Path(
                    "../projetos/mean-stack-angular6-crud-example/src/app/app.component.spec.ts"
                ),
                Path(
                    "../projetos/mean-stack-angular6-crud-example/src/app/book-detail/book-detail.component.spec.ts"
                ),
                Path(
                    "../projetos/mean-stack-angular6-crud-example/src/app/book-detail/book-detail.component.ts"
                ),
                Path(
                    "../projetos/mean-stack-angular6-crud-example/src/app/book-detail/book-detail.component.html"
                ),
                Path(
                    "../projetos/mean-stack-angular6-crud-example/src/app/book-detail/book-detail.component.css"
                ),
                Path(
                    "../projetos/mean-stack-angular6-crud-example/src/app/book/book.component.spec.ts"
                ),
                Path(
                    "../projetos/mean-stack-angular6-crud-example/src/app/app.component.ts"
                ),
                Path(
                    "../projetos/mean-stack-angular6-crud-example/src/app/app.module.ts"
                ),
            ],
        }
    ],
    "java >=8": [
        {
            "name": "com.springboot.demo",
            "path": Path("../projetos/Java/springboot-shiro/pom.xml"),
            "dependencies": [
                {"name": "org.springframework.boot.spring-boot-starter", "version": ""},
                {
                    "name": "org.springframework.boot.spring-boot-starter-test",
                    "version": "",
                },
                {
                    "name": "org.springframework.boot.spring-boot-starter-web",
                    "version": "",
                },
                {
                    "name": "org.springframework.boot.spring-boot-starter-thymeleaf",
                    "version": "",
                },
                {"name": "mysql.mysql-connector-java", "version": ""},
                {"name": "com.baomidou.mybatis-plus-boot-starter", "version": "3.1.0"},
                {"name": "com.baomidou.mybatis-plus-generator", "version": "3.1.0"},
            ],
            "source_folders": [
                Path("../projetos/Java/springboot-shiro"),
                Path("../projetos/Java/springboot-hoki"),
                Path("../projetos/Java/springboot-pefu"),
            ],
            "source_files": [
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/domain/QueryRequest.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/domain/ResponseBo.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/CodeGenerator.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/App.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/GeneratorUtils.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/Swagger2.java"
                ),
                Path(
                    "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/MybatisPlusConfig.java"
                ),
                Path(
                    "../projetos/Java/springboot-hoki/src/main/java/com/springboot/demo/common/config/main.java"
                ),
                Path(
                    "../projetos/Java/springboot-hoki/src/main/java/com/springboot/demo/common/config/Class.java"
                ),
                Path(
                    "../projetos/Java/springboot-pefu/src/main/java/com/springboot/demo/common/config/Teste.java"
                ),
                Path(
                    "../projetos/Java/springboot-pefu/src/main/java/com/springboot/demo/common/config/Teste2.java"
                ),
                Path(
                    "../projetos/Java/springboot-pefu/src/main/java/com/springboot/demo/common/config/Teste3.java"
                ),
            ],
        },
        {
            "name": "org.seckill.seckill",
            "path": Path("../projetos/Java/seckill/pom.xml"),
            "dependencies": [
                {"name": "junit.junit", "version": "4.11"},
                {"name": "org.slf4j.slf4j-api", "version": "1.7.12"},
                {"name": "ch.qos.logback.logback-core", "version": "1.1.1"},
                {"name": "ch.qos.logback.logback-classic", "version": "1.1.1"},
                {"name": "mysql.mysql-connector-java", "version": "5.1.35"},
                {"name": "c3p0.c3p0", "version": "0.9.1.2"},
                {"name": "org.mybatis.mybatis", "version": "3.3.0"},
                {"name": "org.mybatis.mybatis-spring", "version": "1.2.3"},
                {"name": "taglibs.standard", "version": "1.1.2"},
                {"name": "jstl.jstl", "version": "1.2"},
                {
                    "name": "com.fasterxml.jackson.core.jackson-databind",
                    "version": "2.9.10.1",
                },
                {"name": "javax.servlet.javax.servlet-api", "version": "3.1.0"},
                {"name": "org.springframework.spring-core", "version": "4.1.7.RELEASE"},
                {
                    "name": "org.springframework.spring-beans",
                    "version": "4.1.7.RELEASE",
                },
                {
                    "name": "org.springframework.spring-context",
                    "version": "4.1.7.RELEASE",
                },
                {"name": "org.springframework.spring-jdbc", "version": "4.1.7.RELEASE"},
                {"name": "org.springframework.spring-tx", "version": "4.1.7.RELEASE"},
                {"name": "org.springframework.spring-web", "version": "4.1.7.RELEASE"},
                {
                    "name": "org.springframework.spring-webmvc",
                    "version": "4.1.7.RELEASE",
                },
                {"name": "org.springframework.spring-test", "version": "4.1.7.RELEASE"},
            ],
            "source_folders": [
                Path("../projetos/Java/seckill"),
                Path("../projetos/Java/components"),
            ],
            "source_files": [
                Path(
                    "../projetos/Java/seckill/src/main/java/org/seckill/enums/SeckillStatEnum.java"
                ),
                Path(
                    "../projetos/Java/seckill/src/main/java/org/seckill/web/SeckillController.java"
                ),
                Path(
                    "../projetos/Java/seckill/src/main/java/org/seckill/dto/SeckillExecutionRsp.java"
                ),
                Path(
                    "../projetos/Java/seckill/src/main/java/org/seckill/dto/SeckillResult.java"
                ),
                Path(
                    "../projetos/Java/seckill/src/main/java/org/seckill/dto/ExposerRsp.java"
                ),
                Path(
                    "../projetos/Java/components/src/test/java/org/dao/SuccessKilledDaoTest.java"
                ),
                Path(
                    "../projetos/Java/components/src/test/java/org/seckill/service/SeckillServiceTest.java"
                ),
            ],
        },
    ],
    "react ^18.2.0": [
        {
            "name": "react-native-svg",
            "path": Path("../projetos/react/package.json"),
            "dependencies": [
                {"name": "css-select", "version": "^5.1.0"},
                {"name": "react-test-renderer", "version": "^18.2.0"},
                {"name": "css-tree", "version": "^1.1.3"},
                {"name": "babel-jest", "version": "^28.1.0"},
                {"name": "@typescript-eslint/eslint-plugin", "version": "^5.11.0"},
                {"name": "release-it", "version": "^14.12.5"},
                {"name": "eslint-plugin-standard", "version": "^5.0.0"},
                {"name": "eslint-config-prettier", "version": "^8.3.0"},
                {"name": "eslint-import-resolver-babel-module", "version": "^5.3.2"},
                {"name": "react-native", "version": "*"},
                {"name": "husky", "version": "^8.0.1"},
                {"name": "@types/react", "version": "^18.2.18"},
                {"name": "react-native-windows", "version": "^0.72.4"},
                {"name": "@react-native-community/eslint-plugin", "version": "^1.2.0"},
                {"name": "@types/jest", "version": "^27.5.2"},
                {"name": "lint-staged", "version": "^13.0.3"},
                {"name": "react", "version": "*"},
                {"name": "eslint-plugin-n", "version": "^16.0.0"},
                {"name": "@react-native-community/eslint-config", "version": "^3.0.2"},
                {"name": "@react-native/babel-plugin-codegen", "version": "^0.71.0"},
                {"name": "babel-eslint", "version": "^10.1.0"},
                {"name": "babel-plugin-module-resolver", "version": "^5.0.0"},
                {"name": "eslint-plugin-promise", "version": "^6.1.1"},
                {"name": "prettier", "version": "3.0.1"},
            ],
            "source_folders": [Path("../projetos/react/src")],
            "source_files": [
                Path("../projetos/react/src/xml.tsx"),
                Path("../projetos/react/src/css/index.tsx"),
                Path("../projetos/react/src/css/LocalSvg.tsx"),
                Path("../projetos/react/src/css/css.tsx"),
                Path("../projetos/react/src/elements/Circle.tsx"),
                Path("../projetos/react/src/elements/Line.tsx"),
                Path("../projetos/react/src/elements/Shape.tsx"),
                Path("../projetos/react/src/elements/Image.tsx"),
                Path("../projetos/react/src/elements/Path.tsx"),
                Path("../projetos/react/src/ReactNativeSVG.web.ts"),
                Path("../projetos/react/src/fabric/IOSSvgViewNativeComponent.ts"),
                Path("../projetos/react/src/fabric/SymbolNativeComponent.ts"),
                Path("../projetos/react/src/fabric/PatternNativeComponent.ts"),
                Path("../projetos/react/src/fabric/RadialGradientNativeComponent.ts"),
                Path("../projetos/react/src/fabric/TSpanNativeComponent.ts"),
                Path("../projetos/react/src/fabric/ImageNativeComponent.ts"),
                Path("../projetos/react/src/fabric/NativeSvgViewModule.ts"),
                Path("../projetos/react/src/fabric/ForeignObjectNativeComponent.ts"),
                Path("../projetos/react/src/fabric/GroupNativeComponent.ts"),
                Path("../projetos/react/src/fabric/RectNativeComponent.ts"),
                Path("../projetos/react/src/fabric/MaskNativeComponent.ts"),
                Path("../projetos/react/src/fabric/TextNativeComponent.ts"),
                Path("../projetos/react/src/fabric/DefsNativeComponent.ts"),
                Path("../projetos/react/src/fabric/PathNativeComponent.ts"),
                Path("../projetos/react/src/fabric/ClipPathNativeComponent.ts"),
                Path("../projetos/react/src/fabric/UseNativeComponent.ts"),
                Path("../projetos/react/src/fabric/NativeSvgRenderableModule.ts"),
                Path("../projetos/react/src/fabric/TextPathNativeComponent.ts"),
                Path("../projetos/react/src/fabric/LinearGradientNativeComponent.ts"),
                Path("../projetos/react/src/fabric/index.ts"),
                Path("../projetos/react/src/fabric/utils.ts"),
            ],
        }
    ],
}


def make_simple_project_report() -> ProjectReport:
    project_data = ProjectData.factory(
        {
            "name": "ReactProject",
            "path": Path("/path/to/reactproject"),
            "dependencies": ["react", "react-dom", "react-router-dom", "axios"],
            "source_folders": [Path("/path/to/reactproject/src")],
            "source_files": [
                Path("/path/to/reactproject/src/index.js"),
                Path("/path/to/reactproject/src/App.js"),
                Path("/path/to/reactproject/src/components/MyComponent.js"),
            ],
        }
    )
    project_metadata = ProjectType(
        name="React",
        version="1.0",
        source_file_extensions=["js", "jsx"],
        metadata_file_extensions=None,
        metadata_file_names=["package.json"],
    )
    challenge = Challenge.DEPENDENCY_FUZZY_VERSION
    location = Location(Path("/path/to/reactproject/src/index.js"), 10, 30)
    project_metadata_instance = ProjectMetadata(project_metadata, project_data)
    challenge_list = [ChallengeInstance(challenge, location)]
    project_report = ProjectReport(project_metadata_instance, challenge_list)
    project_reports = [project_report]
    return project_reports


def make_project_report_with_5_challenges_on_same_project() -> ProjectReport:
    project_data = ProjectData.factory(
        {
            "name": "ReactProject",
            "path": Path("/path/to/reactproject"),
            "dependencies": ["react", "react-dom", "react-router-dom", "axios"],
            "source_folders": [Path("/path/to/reactproject/src")],
            "source_files": [
                Path("/path/to/reactproject/src/index.js"),
                Path("/path/to/reactproject/src/App.js"),
                Path("/path/to/reactproject/src/components/MyComponent.js"),
            ],
        }
    )

    project_metadata = ProjectType(
        name="React",
        version="1.0",
        source_file_extensions=["js", "jsx"],
        metadata_file_extensions=None,
        metadata_file_names=["package.json"],
    )

    project_metadata_instance = ProjectMetadata(project_metadata, project_data)

    challenges = [
        Challenge.DEPENDENCY_FUZZY_VERSION,
        Challenge.FLAKY_TESTS,
        Challenge.MISALIGNED_LOCAL_AND_REMOTE,
        Challenge.HARDCODED_AUTHENTICATION_DATA,
        Challenge.SLOW_BUILD,
    ]

    locations = [
        Location(Path("/path/to/reactproject/src/index.js"), 10, 30),
        Location(Path("/path/to/reactproject/src/App.js"), 15, 40),
        Location(Path("/path/to/reactproject/src/components/MyComponent.js"), 20, 50),
        Location(Path("/path/to/reactproject/src/index.js"), 25, 60),
        Location(Path("/path/to/reactproject/src/App.js"), 30, 70),
    ]

    challenge_instances = [
        ChallengeInstance(challenge, location)
        for challenge, location in zip(challenges, locations)
    ]

    project_report = ProjectReport(project_metadata_instance, challenge_instances)
    project_reports = [project_report]
    return project_reports


def make_project_report_with_5_projects():
    projects_data = [
        {
            "name": "ReactProject",
            "path": Path("/path/to/reactproject"),
            "dependencies": ["react", "react-dom", "react-router-dom", "axios"],
            "source_folders": [Path("/path/to/reactproject/src")],
            "source_files": [
                Path("/path/to/reactproject/src/index.js"),
                Path("/path/to/reactproject/src/App.js"),
            ],
        },
        {
            "name": "NodeProject",
            "path": Path("/path/to/nodeproject"),
            "dependencies": ["express", "mongoose", "cors"],
            "source_folders": [Path("/path/to/nodeproject/src")],
            "source_files": [
                Path("/path/to/nodeproject/src/server.js"),
                Path("/path/to/nodeproject/src/routes/api.js"),
            ],
        },
        {
            "name": "JavaProject",
            "path": Path("/path/to/javaproject"),
            "dependencies": ["spring-boot", "hibernate", "thymeleaf"],
            "source_folders": [Path("/path/to/javaproject/src/main/java")],
            "source_files": [
                Path("/path/to/javaproject/src/main/java/com/example/Application.java"),
                Path(
                    "/path/to/javaproject/src/main/java/com/example/controller/HomeController.java"
                ),
            ],
        },
        {
            "name": "AngularProject",
            "path": Path("/path/to/angularproject"),
            "dependencies": ["@angular/core", "@angular/common", "@angular/router"],
            "source_folders": [Path("/path/to/angularproject/src")],
            "source_files": [
                Path("/path/to/angularproject/src/main.ts"),
                Path("/path/to/angularproject/src/app/app.component.ts"),
            ],
        },
        {
            "name": "ASPNetProject",
            "path": Path("/path/to/aspnetproject"),
            "dependencies": ["Microsoft.AspNetCore", "Microsoft.EntityFrameworkCore"],
            "source_folders": [Path("/path/to/aspnetproject/Controllers")],
            "source_files": [
                Path("/path/to/aspnetproject/Controllers/HomeController.cs"),
                Path("/path/to/aspnetproject/Models/ApplicationDbContext.cs"),
            ],
        },
    ]
    project_metadata = ProjectType(
        name="ProjectType",
        version="1.0",
        source_file_extensions=["js", "jsx", "ts", "java", "cs"],
        metadata_file_extensions=None,
        metadata_file_names=["package.json"],
    )
    project_metadata_instances = [
        ProjectMetadata(project_metadata, ProjectData.factory(data))
        for data in projects_data
    ]
    challenges = [
        Challenge.FLAKY_TESTS,
        Challenge.SLOW_BUILD,
        Challenge.HARDCODED_AUTHENTICATION_DATA,
        Challenge.MISALIGNED_LOCAL_AND_REMOTE,
        Challenge.DEPENDENCY_FUZZY_VERSION,
    ]
    locations = [
        Location(Path("/path/to/reactproject/src/index.js"), 10, 20),
        Location(Path("/path/to/nodeproject/src/server.js"), 15, 25),
        Location(
            Path("/path/to/javaproject/src/main/java/com/example/Application.java"),
            20,
            30,
        ),
        Location(Path("/path/to/angularproject/src/main.ts"), 25, 35),
        Location(Path("/path/to/aspnetproject/Controllers/HomeController.cs"), 30, 40),
    ]
    challenge_instances = [
        ChallengeInstance(challenge, location)
        for challenge, location in zip(challenges, locations)
    ]
    project_reports = [
        ProjectReport(metadata_instance, [challenge_instance])
        for metadata_instance, challenge_instance in zip(
            project_metadata_instances, challenge_instances
        )
    ]
    project_reports
    return project_reports
