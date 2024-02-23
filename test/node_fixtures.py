from test.base_fixtures import create_project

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
    "express": "^4.16.2",
    "express-session": "^1.15.6",
    "lodash": "^4.15.0",
    "mkdirp": "^0.5.1",
    "socket.io": "^2.0.4",
    "stringify-object": "^3.2.1",
    "tar": "^4.2.0",
    "urldecode": "^1.0.1",
    "yargs": "^9.0.1"
  },
  "dist": {
    "integrity": "sha512-ml+lOJwPaG4beUL31/V5A9F12tW6kVtsUg3LzF2DgU9P9NTkLoEz52n+FrWhYB/vRbyXQ0puWet04PVK6+xGSw==",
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
