from test.base_fixtures import create_project, make_dependency

from cplighthouse.plugins.stack_identification.node_identifier import (
    NodeIdentifierPlugin,
)


def get_node_identifier():
    return NodeIdentifierPlugin()


simple_package_json_with_a_next_dependency = r"""
{
  "name": "test",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "next lint"
  },
  "dependencies": {
    "react": "^18",
    "react-dom": "^18",
    "next": "14.2.4"
  },
  "devDependencies": {
    "typescript": "^5",
    "@types/node": "^20",
    "@types/react": "^18",
    "@types/react-dom": "^18",
    "postcss": "^8",
    "tailwindcss": "^3.4.1",
    "eslint": "^8",
    "eslint-config-next": "14.2.4"
  }
}

"""

simple_package_json_content = r"""
{
  "name": "enduro",
  "version": "1.4.46",
  "description": "Minimalistic, lean & mean static page generator / cms",
  "main": "index.js",
  "author": {
    "name": "Martin Gottweis"
  },
  "bin": {
    "enduro": "./cli.js"
  },
  "bugs": {
    "url": "https://github.com/Gottwik/Enduro/issues"
  },
  "dependencies": {
    "express": "",
    "socket.io": "",
    "puppeteer": "",
    "hapi": "",
    "koa": "",
    "nestjs": "",
    "loopback": "",
    "meteor": "",
    "adonisjs": "",
    "urldecode": "^1.0.1",
    "yargs": "^9.0.1"
  },
  "dist": {
    "shasum": "4ceaaf61faa0bb11163f545f98bfb0efa36297e2",
    "tarball": "https://registry.npmjs.org/enduro/-/enduro-1.4.38.tgz"
  },
  "engines": {
    "node": ">= 6"
  },
  "gitHead": "c662f44c8f1fe8d8210c4442b6efb58e2e7cca2f",
  "homepage": "http://www.endurojs.com",
  "keywords": [
    "cms",
    "page generator",
    "handlebars",
    "static page generator"
  ],
  "optionalDependencies": {},
  "readme": "README.md",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/Gottwik/enduro.git"
  },
  "scripts": {
    "test": "mocha --recursive --bail",
    "to": "mocha --recursive --bail --grep online_test -i"
  }
}
"""

simple_package_json_content_with_workspace = r"""
{
  "name": "enduro",
  "version": "1.4.46",
  "workspaces": ["packages/*"],
  "description": "Minimalistic, lean & mean static page generator / cms",
  "main": "index.js",
  "author": {
    "name": "Martin Gottweis"
  },
  "bin": {
    "enduro": "./cli.js"
  },
  "bugs": {
    "url": "https://github.com/Gottwik/Enduro/issues"
  },
  "dependencies": {
    "express": "",
    "socket.io": "",
    "puppeteer": "",
    "hapi": "",
    "koa": "",
    "nestjs": "",
    "loopback": "",
    "meteor": "",
    "adonisjs": "",
    "urldecode": "^1.0.1",
    "yargs": "^9.0.1"
  },
  "dist": {
    "shasum": "4ceaaf61faa0bb11163f545f98bfb0efa36297e2",
    "tarball": "https://registry.npmjs.org/enduro/-/enduro-1.4.38.tgz"
  },
  "engines": {
    "node": ">= 6"
  },
  "gitHead": "c662f44c8f1fe8d8210c4442b6efb58e2e7cca2f",
  "homepage": "http://www.endurojs.com",
  "keywords": [
    "cms",
    "page generator",
    "handlebars",
    "static page generator"
  ],
  "optionalDependencies": {},
  "readme": "README.md",
  "repository": {
    "type": "git",
    "url": "git+https://github.com/Gottwik/enduro.git"
  },
  "scripts": {
    "test": "mocha --recursive --bail",
    "to": "mocha --recursive --bail --grep online_test -i"
  }
}
"""

package_json_from_a_real_repository = r"""
{
  "name": "@nestjs/core",
  "version": "10.2.7",
  "description": "Modern, fast, powerful node.js web framework",
  "homepage": "https://nestjs.com",
  "repository": {
    "type": "git",
    "url": "https://github.com/nestjs/nest.git"
  },
  "funding": {
    "type": "opencollective",
    "url": "https://opencollective.com/nest"
  },
  "license": "MIT",
  "author": "Kamil Mysliwiec",
  "scripts": {
    "build": "tsc -b -v packages",
    "postbuild": "npm run move:node_modules",
    "build:dev": "tsc -b -v packages --watch",
    "prebuild:prod": "npm run clean",
    "build:prod": "tsc -b -v packages",
    "changelog": "lerna-changelog",
    "clean": "tsc -b --clean packages",
    "move:samples": "gulp move:samples",
    "move:node_modules": "gulp move:node_modules",
    "codechecks:benchmarks": "codechecks ./tools/benchmarks/check-benchmarks.ts",
    "coverage": "nyc report --reporter=text-lcov | coveralls -v",
    "postinstall": "opencollective",
    "test": "mocha packages/**/*.spec.ts",
    "test:dev": "mocha -w --watch-files \"packages\" packages/**/*.spec.ts",
    "pretest:cov": "npm run clean",
    "test:cov": "nyc mocha packages/**/*.spec.ts --reporter spec",
    "test:docker:up": "docker-compose -f integration/docker-compose.yml up -d",
    "test:docker:down": "docker-compose -f integration/docker-compose.yml down",
    "lint:integration": "eslint 'integration/*/{,!(node_modules)/**/}/*.ts'",
    "lint:packages": "eslint 'packages/**/**.ts' --ignore-pattern 'packages/**/*.spec.ts'",
    "lint:spec": "eslint 'packages/**/**.spec.ts'",
    "prerelease": "gulp copy-misc",
    "prepublishOnly": "npm run changelog | pbcopy",
    "prepare": "husky"
  },
  "lint-staged": {
    "**/*.ts": [
      "prettier --ignore-path ./.prettierignore --write"
    ],
    "packages/**/*.json": [
      "prettier --ignore-path ./.prettierignore --write"
    ]
  },
  "dependencies": {
    "@nuxtjs/opencollective": "0.3.2",
    "class-transformer": "0.5.1",
    "class-validator": "0.14.1",
    "cli-color": "2.0.3",
    "cors": "2.8.5",
    "express": "4.18.2",
    "fast-json-stringify": "5.12.0",
    "fast-safe-stringify": "2.1.1",
    "graphql-subscriptions": "2.0.0",
    "iterare": "1.2.1",
    "object-hash": "3.0.0",
    "path-to-regexp": "3.2.0",
    "reflect-metadata": "0.2.1",
    "rxjs": "7.8.1",
    "socket.io": "4.7.4",
    "tslib": "2.6.2",
    "uid": "2.0.2",
    "uuid": "9.0.1"
  },
  "devDependencies": {
    "@apollo/server": "4.10.0",
    "@codechecks/client": "0.1.12",
    "@commitlint/cli": "19.0.3",
    "@commitlint/config-angular": "19.0.3",
    "@fastify/cors": "9.0.1",
    "@fastify/formbody": "7.4.0",
    "@fastify/middie": "8.3.0",
    "@fastify/multipart": "8.1.0",
    "@fastify/static": "7.0.1",
    "@fastify/view": "9.0.0",
    "@grpc/grpc-js": "1.10.1",
    "@grpc/proto-loader": "0.7.10",
    "@nestjs/apollo": "12.1.0",
    "@nestjs/graphql": "12.1.1",
    "@nestjs/mongoose": "10.0.4",
    "@nestjs/typeorm": "10.0.2",
    "@types/amqplib": "0.10.5",
    "@types/bytes": "3.1.4",
    "@types/chai": "4.3.11",
    "@types/chai-as-promised": "7.1.8",
    "@types/cors": "2.8.17",
    "@types/express": "4.17.21",
    "@types/gulp": "4.0.17",
    "@types/http-errors": "2.0.4",
    "@types/mocha": "10.0.6",
    "@types/node": "20.11.22",
    "@types/sinon": "17.0.3",
    "@types/supertest": "2.0.16",
    "@types/ws": "8.5.10",
    "@typescript-eslint/eslint-plugin": "7.1.0",
    "@typescript-eslint/parser": "7.1.0",
    "amqp-connection-manager": "4.1.14",
    "amqplib": "0.10.3",
    "artillery": "2.0.6",
    "body-parser": "1.20.2",
    "bytes": "3.1.2",
    "cache-manager": "5.4.0",
    "cache-manager-redis-store": "3.0.1",
    "chai": "4.4.1",
    "chai-as-promised": "7.1.1",
    "clang-format": "1.8.0",
    "commitlint-circle": "1.0.0",
    "concurrently": "8.2.2",
    "conventional-changelog": "5.1.0",
    "core-js": "3.36.0",
    "coveralls": "3.1.1",
    "delete-empty": "3.0.0",
    "engine.io-client": "6.5.3",
    "eslint": "8.57.0",
    "eslint-config-prettier": "9.1.0",
    "eslint-plugin-import": "2.29.1",
    "eventsource": "2.0.2",
    "fancy-log": "2.0.0",
    "fastify": "4.26.1",
    "graphql": "16.8.1",
    "graphql-tools": "9.0.1",
    "gulp": "4.0.2",
    "gulp-clang-format": "1.0.27",
    "gulp-clean": "0.4.0",
    "gulp-sourcemaps": "3.0.0",
    "gulp-typescript": "5.0.1",
    "gulp-watch": "5.0.1",
    "http-errors": "2.0.0",
    "husky": "9.0.11",
    "imports-loader": "5.0.0",
    "ioredis": "5.3.2",
    "json-loader": "0.5.7",
    "kafkajs": "2.2.4",
    "lerna": "2.11.0",
    "lerna-changelog": "2.2.0",
    "light-my-request": "5.11.1",
    "lint-staged": "15.2.2",
    "markdown-table": "2.0.0",
    "merge-graphql-schemas": "1.7.8",
    "mocha": "10.3.0",
    "mongoose": "8.2.0",
    "mqtt": "5.3.6",
    "multer": "1.4.4",
    "mysql2": "3.9.2",
    "nats": "2.19.0",
    "nodemon": "3.1.0",
    "nyc": "14.1.1",
    "prettier": "3.2.5",
    "redis": "4.6.13",
    "rxjs-compat": "6.6.7",
    "sinon": "17.0.1",
    "sinon-chai": "3.7.0",
    "socket.io-client": "4.7.4",
    "subscriptions-transport-ws": "0.11.0",
    "supertest": "6.3.3",
    "ts-morph": "21.0.1",
    "ts-node": "10.9.2",
    "typeorm": "0.3.20",
    "typescript": "5.3.3",
    "wrk": "1.2.1",
    "ws": "8.16.0"
  },
  "engines": {
    "node": ">= 16"
  },
  "collective": {
    "type": "opencollective",
    "url": "https://opencollective.com/nest",
    "donation": {
      "text": "Become a partner:"
    }
  },
  "changelog": {
    "labels": {
      "type: feature :tada:": "Features",
      "type: bug :sob:": "Bug fixes",
      "type: enhancement :wolf:": "Enhancements",
      "type: docs :page_facing_up:": "Docs",
      "type: code style": "Code style tweaks",
      "dependencies": "Dependencies"
    }
  },
  "nyc": {
    "include": [
      "packages/**/*.ts"
    ],
    "exclude": [
      "**/*.js",
      "**/*.d.ts",
      "**/*.spec.ts",
      "packages/**/adapters/*.ts",
      "packages/**/nest-*.ts",
      "packages/**/test/**/*.ts",
      "packages/core/errors/**/*",
      "packages/common/exceptions/*.ts",
      "packages/common/utils/load-package.util.ts",
      "packages/microservices/exceptions/",
      "packages/microservices/microservices-module.ts",
      "packages/core/middleware/middleware-module.ts",
      "packages/core/discovery/discovery-service.ts",
      "packages/core/injector/module-ref.ts",
      "packages/core/injector/instance-links-host.ts",
      "packages/core/helpers/context-id-factory.ts",
      "packages/websockets/socket-module.ts",
      "packages/common/cache/**/*",
      "packages/common/serializer/**/*",
      "packages/common/services/*.ts"
    ],
    "extension": [
      ".ts"
    ],
    "require": [
      "ts-node/register"
    ],
    "reporter": [
      "text-summary",
      "html"
    ],
    "sourceMap": true,
    "instrument": true
  },
  "mocha": {
    "require": [
      "ts-node/register",
      "tsconfig-paths/register",
      "node_modules/reflect-metadata/Reflect.js",
      "hooks/mocha-init-hook.ts"
    ],
    "exit": true
  }
}
"""


def make_project_with_next_dependency(folder_path):
    project_file = {
        "package.json": simple_package_json_with_a_next_dependency,
        "package-lock.json": None,
        "jsconfig.json": None,
        "next.config.mjs": None,
    }
    return create_project(folder_path, project_file)


def make_node_project_with_6_src_files(folder_path):
    project_files = {
        "package.json": simple_package_json_content,
        "src/App.cjs": None,
        "src/App.js": None,
        "src/App_test.mjs": None,
        "src/index.js": None,
        "src/logo.svg": None,
        "src/reportWebVitals.js": None,
        "src/setupTests.js": None,
    }
    return create_project(folder_path, project_files)


def make_nested_node_project(folder_path):
    project_files = {
        "nested/package.json": simple_package_json_content,
        "nested/src/App.js": None,
        "nested/src/App.test.js": None,
        "nested/src/index.mjs": None,
        "nested/src/index.js": None,
        "nested/src/logo.svg": None,
        "nested/src/reportWebVitals.js": None,
        "nested/src/setupTests.js": None,
    }
    return create_project(folder_path, project_files)


def make_node_project_with_source_file_in_packages(folder_path):
    project_files = {
        "package.json": simple_package_json_content_with_workspace,
        "packages/App.js": None,
        "packages/App.test.js": None,
        "packages/index.mjs": None,
        "packages/index.js": None,
        "packages/logo.svg": None,
        "packages/reportWebVitals.js": None,
        "packages/setupTests.js": None,
    }
    return create_project(folder_path, project_files)


def make_node_project_with_source_files_in_the_root_path(folder_path):
    project_files = {
        "package.json": simple_package_json_content,
        "App.js": None,
        "App.test.js": None,
        "index.cjs": None,
        "index.js": None,
        "logo.svg": None,
        "reportWebVitals.js": None,
        "setupTests.js": None,
    }
    return create_project(folder_path, project_files)


def make_node_project_with_a_real_package_json(folder_path):
    project_files = {
        "package.json": package_json_from_a_real_repository,
        "App.js": None,
        "App.test.js": None,
        "index.cjs": None,
        "index.js": None,
        "logo.svg": None,
        "reportWebVitals.js": None,
        "setupTests.js": None,
    }
    return create_project(folder_path, project_files)


def make_node_modules(folder_path):
    project_files = {
        "node_modules/nested/package.json": simple_package_json_content,
        "node_modules/nested/src/App.js": None,
        "node_modules/nested/src/App.test.js": None,
        "node_modules/nested/src/index.cjs": None,
        "node_modules/nested/src/index.js": None,
        "node_modules/nested/src/logo.svg": None,
        "node_modules/nested/src/reportWebVitals.js": None,
        "node_modules/nested/src/setupTests.js": None,
    }
    return create_project(folder_path, project_files)


def make_2_node_projects_with_12_src_files(folder_path):
    folder = make_nested_node_project(folder_path)
    return make_node_project_with_6_src_files(folder)


def make_node_project_with_node_modules(folder_path):
    folder = make_node_modules(folder_path)
    return make_node_project_with_6_src_files(folder)


def make_express_socket_puppeteer_dependency():
    return (
        make_dependency("express", "")
        and make_dependency("socket.io", "")
        and make_dependency("puppeteer", "")
    )


def make_hapi_koa_nestjs_dependency():
    return (
        make_dependency("hapi", "")
        and make_dependency("koa", "")
        and make_dependency("nestjs", "")
    )


def make_loopback_meteor_adonisjs_dependency():
    return (
        make_dependency("loopback", "")
        and make_dependency("meteor", "")
        and make_dependency("adonisjs", "")
    )
