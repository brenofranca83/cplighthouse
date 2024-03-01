from test.base_fixtures import create_project, make_dependency

from cplighthouse.plugins.node_identifier import NodeIdentifierPlugin


def get_node_identifier():
    return NodeIdentifierPlugin()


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
