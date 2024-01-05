from ..base_fixtures import create_project

data_json_with_1_project = r"""
{
    "java >=8": [
        {
            "name": "Java Project",
            "path": "../projetos/Java/springboot-shiro/pom.xml",
            "dependencies": [
                {
                    "name": "org.springframework.boot.spring-boot-starter",
                    "version": "3.1.0"
                },
                {
                    "name": "Java.spring-boot-starter-test",
                    "version": "5.0.1"
                },
                {
                    "name": "Java.spring-boot-starter-web",
                    "version": "1.1.2"
                },
                {
                    "name": "Java.spring-boot-starter-thymeleaf",
                    "version": "3.4.0"
                }
            ],
            "source_folders": [
                "../projetos/Java/springboot-shiro"
            ],
            "source_files": [
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/domain/QueryRequest.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/domain/ResponseBo.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/CodeGenerator.java"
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
                "../projetos/java-design-patterns/fanout-fanin/src/main/java/com/iluwatar/fanout/fanin/App.java"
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
                "../projetos/java-design-patterns/circuit-breaker/src/main/java/com/iluwatar/circuitbreaker/CircuitBreaker.java"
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
                }
            ],
            "source_folders": [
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
                "../projetos/mean-stack-angular6-crud-example/src/app/app.component.css"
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
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/auth/ShiroRealm.java"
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
                }
            ],
            "source_folders": [
                "../projetos/mean-stack-angular6-crud-example/e2e",
                "../projetos/mean-stack-angular6-crud-example/src"
            ],
            "source_files": [
                "../projetos/mean-stack-angular6-crud-example/src/environments/environment.prod.ts",
                "../projetos/mean-stack-angular6-crud-example/src/environments/environment.ts",
                "../projetos/mean-stack-angular6-crud-example/src/polyfills.ts",
                "../projetos/mean-stack-angular6-crud-example/src/index.html",
                "../projetos/mean-stack-angular6-crud-example/src/main.ts",
                "../projetos/mean-stack-angular6-crud-example/e2e/home.html",
                "../projetos/mean-stack-angular6-crud-example/e2e/style.css"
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
                "../projetos/angular-12-crud/src/main.ts"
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
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/GeneratorUtils.java"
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

data_json_with_3_stacks = r"""
{
    "angular >=6,^16": [
        {
            "name": "mean-angular6",
            "path": "../projetos/mean-stack-angular6-crud-example/package.json",
            "dependencies": [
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
                    "name": "mongoose",
                    "version": "^5.1.1"
                },
                {
                    "name": "zone.js",
                    "version": "^0.8.26"
                },
                {
                    "name": "@angular/compiler",
                    "version": "^6.0.0"
                },
                {
                    "name": "@angular/platform-browser",
                    "version": "^6.0.0"
                },
                {
                    "name": "rxjs",
                    "version": "^6.0.0"
                },
                {
                    "name": "@angular/http",
                    "version": "^6.0.0"
                },
                {
                    "name": "@angular/animations",
                    "version": "^6.0.0"
                },
                {
                    "name": "karma-chrome-launcher",
                    "version": "~2.2.0"
                },
                {
                    "name": "@angular/router",
                    "version": "^6.0.0"
                },
                {
                    "name": "@angular/platform-browser-dynamic",
                    "version": "^6.0.0"
                }
            ],
            "source_folders": [
                "../projetos/mean-stack-angular6-crud-example/src"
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
                "../projetos/mean-stack-angular6-crud-example/src/app/app.component.ts",
                "../projetos/mean-stack-angular6-crud-example/src/app/app.module.ts"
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
                }
            ],
            "source_folders": [
                "../projetos/Java/springboot-shiro",
                "../projetos/Java/springboot-hoki",
                "../projetos/Java/springboot-pefu"

            ],
            "source_files": [
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/domain/QueryRequest.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/domain/ResponseBo.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/CodeGenerator.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/App.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/generatir/GeneratorUtils.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/Swagger2.java",
                "../projetos/Java/springboot-shiro/src/main/java/com/springboot/demo/common/config/MybatisPlusConfig.java",
                "../projetos/Java/springboot-hoki/src/main/java/com/springboot/demo/common/config/main.java",
                "../projetos/Java/springboot-hoki/src/main/java/com/springboot/demo/common/config/Class.java",
                "../projetos/Java/springboot-pefu/src/main/java/com/springboot/demo/common/config/Teste.java",
                "../projetos/Java/springboot-pefu/src/main/java/com/springboot/demo/common/config/Teste2.java",
                "../projetos/Java/springboot-pefu/src/main/java/com/springboot/demo/common/config/Teste3.java"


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
                "../projetos/Java/seckill",
                "../projetos/Java/components"

            ],
            "source_files": [
                "../projetos/Java/seckill/src/main/java/org/seckill/enums/SeckillStatEnum.java",
                "../projetos/Java/seckill/src/main/java/org/seckill/web/SeckillController.java",
                "../projetos/Java/seckill/src/main/java/org/seckill/dto/SeckillExecutionRsp.java",
                "../projetos/Java/seckill/src/main/java/org/seckill/dto/SeckillResult.java",
                "../projetos/Java/seckill/src/main/java/org/seckill/dto/ExposerRsp.java",
                "../projetos/Java/components/src/test/java/org/dao/SuccessKilledDaoTest.java",
                "../projetos/Java/components/src/test/java/org/seckill/service/SeckillServiceTest.java"
            ]
        }
    ],
    "react ^18.2.0": [
        {
            "name": "react-native-svg",
            "path": "../projetos/react/package.json",
            "dependencies": [
                {
                    "name": "css-select",
                    "version": "^5.1.0"
                },
                {
                    "name": "react-test-renderer",
                    "version": "^18.2.0"
                },
                {
                    "name": "css-tree",
                    "version": "^1.1.3"
                },
                {
                    "name": "babel-jest",
                    "version": "^28.1.0"
                },
                {
                    "name": "@typescript-eslint/eslint-plugin",
                    "version": "^5.11.0"
                },
                {
                    "name": "release-it",
                    "version": "^14.12.5"
                },
                {
                    "name": "eslint-plugin-standard",
                    "version": "^5.0.0"
                },
                {
                    "name": "eslint-config-prettier",
                    "version": "^8.3.0"
                },
                {
                    "name": "eslint-import-resolver-babel-module",
                    "version": "^5.3.2"
                },
                {
                    "name": "react-native",
                    "version": "*"
                },
                {
                    "name": "husky",
                    "version": "^8.0.1"
                },
                {
                    "name": "@types/react",
                    "version": "^18.2.18"
                },
                {
                    "name": "react-native-windows",
                    "version": "^0.72.4"
                },
                {
                    "name": "@react-native-community/eslint-plugin",
                    "version": "^1.2.0"
                },
                {
                    "name": "@types/jest",
                    "version": "^27.5.2"
                },
                {
                    "name": "lint-staged",
                    "version": "^13.0.3"
                },
                {
                    "name": "react",
                    "version": "*"
                },
                {
                    "name": "eslint-plugin-n",
                    "version": "^16.0.0"
                },
                {
                    "name": "@react-native-community/eslint-config",
                    "version": "^3.0.2"
                },
                {
                    "name": "@react-native/babel-plugin-codegen",
                    "version": "^0.71.0"
                },
                {
                    "name": "babel-eslint",
                    "version": "^10.1.0"
                },
                {
                    "name": "babel-plugin-module-resolver",
                    "version": "^5.0.0"
                },
                {
                    "name": "eslint-plugin-promise",
                    "version": "^6.1.1"
                },
                {
                    "name": "prettier",
                    "version": "3.0.1"
                }
            ],
            "source_folders": [
                "../projetos/react/src"
            ],
            "source_files": [
                "../projetos/react/src/xml.tsx",
                "../projetos/react/src/css/index.tsx",
                "../projetos/react/src/css/LocalSvg.tsx",
                "../projetos/react/src/css/css.tsx",
                "../projetos/react/src/elements/Circle.tsx",
                "../projetos/react/src/elements/Line.tsx",
                "../projetos/react/src/elements/Shape.tsx",
                "../projetos/react/src/elements/Image.tsx",
                "../projetos/react/src/elements/Path.tsx",
                "../projetos/react/src/ReactNativeSVG.web.ts",
                "../projetos/react/src/fabric/IOSSvgViewNativeComponent.ts",
                "../projetos/react/src/fabric/SymbolNativeComponent.ts",
                "../projetos/react/src/fabric/PatternNativeComponent.ts",
                "../projetos/react/src/fabric/RadialGradientNativeComponent.ts",
                "../projetos/react/src/fabric/TSpanNativeComponent.ts",
                "../projetos/react/src/fabric/ImageNativeComponent.ts",
                "../projetos/react/src/fabric/NativeSvgViewModule.ts",
                "../projetos/react/src/fabric/ForeignObjectNativeComponent.ts",
                "../projetos/react/src/fabric/GroupNativeComponent.ts",
                "../projetos/react/src/fabric/RectNativeComponent.ts",
                "../projetos/react/src/fabric/MaskNativeComponent.ts",
                "../projetos/react/src/fabric/TextNativeComponent.ts",
                "../projetos/react/src/fabric/DefsNativeComponent.ts",
                "../projetos/react/src/fabric/PathNativeComponent.ts",
                "../projetos/react/src/fabric/ClipPathNativeComponent.ts",
                "../projetos/react/src/fabric/UseNativeComponent.ts",
                "../projetos/react/src/fabric/NativeSvgRenderableModule.ts",
                "../projetos/react/src/fabric/TextPathNativeComponent.ts",
                "../projetos/react/src/fabric/LinearGradientNativeComponent.ts",
                "../projetos/react/src/fabric/index.ts",
                "../projetos/react/src/fabric/utils.ts"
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


def make_data_json_with_3_stacks(folder_path):
    project_files = {
        "data.json": data_json_with_3_stacks,
        "output.html": None,
    }
    return create_project(folder_path, project_files)
