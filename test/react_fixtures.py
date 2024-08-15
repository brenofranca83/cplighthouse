from test.base_fixtures import create_project, make_dependency

from cplighthouse.plugins.stack_identification.react_identifier import (
    ReactIdentifierPlugin,
)


def get_react_identifier():
    return ReactIdentifierPlugin()


simple_package_json_content = r"""
{
  "name": "react-project",
  "version": "0.1.0",
  "private": true,
  "dependencies": {
    "@testing-library/jest-dom": "^5.17.0",
    "@testing-library/react": "^13.4.0",
    "@testing-library/user-event": "^13.5.0",
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-scripts": "5.0.1",
    "web-vitals": "^2.1.4"
  },
  "scripts": {
    "start": "react-scripts start",
    "build": "react-scripts build",
    "test": "react-scripts test",
    "eject": "react-scripts eject"
  },
  "eslintConfig": {
    "extends": [
      "react-app",
      "react-app/jest"
    ]
  },
  "browserslist": {
    "production": [
      ">0.2%",
      "not dead",
      "not op_mini all"
    ],
    "development": [
      "last 1 chrome version",
      "last 1 firefox version",
      "last 1 safari version"
    ]
  }
}
"""

package_json_content_with_workspace = r"""
{
  "name": "react-project",
  "version": "0.1.0",
  "workspaces": ["packages/*"],
  "private": true,
  "dependencies": {
    "@testing-library/jest-dom": "^5.17.0",
    "@testing-library/react": "^13.4.0",
    "@testing-library/user-event": "^13.5.0",
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-scripts": "5.0.1",
    "web-vitals": "^2.1.4"
  },
  "scripts": {
    "start": "react-scripts start",
    "build": "react-scripts build",
    "test": "react-scripts test",
    "eject": "react-scripts eject"
  },
  "eslintConfig": {
    "extends": [
      "react-app",
      "react-app/jest"
    ]
  },
  "browserslist": {
    "production": [
      ">0.2%",
      "not dead",
      "not op_mini all"
    ],
    "development": [
      "last 1 chrome version",
      "last 1 firefox version",
      "last 1 safari version"
    ]
  }
}
"""


def make_react_project_with_7_src_files(folder_path):
    project_files = {
        "package.json": simple_package_json_content,
        "src/App.css": None,
        "src/App.js": None,
        "src/App.test.js": None,
        "src/index.css": None,
        "src/index.js": None,
        "src/logo.svg": None,
        "src/reportWebVitals.js": None,
        "src/setupTests.js": None,
    }
    return create_project(folder_path, project_files)


def make_nested_react_project(folder_path):
    project_files = {
        "nested/package.json": simple_package_json_content,
        "nested/src/App.css": None,
        "nested/src/App.js": None,
        "nested/src/App.test.js": None,
        "nested/src/index.css": None,
        "nested/src/index.js": None,
        "nested/src/logo.svg": None,
        "nested/src/reportWebVitals.js": None,
        "nested/src/setupTests.js": None,
    }
    return create_project(folder_path, project_files)


def make_react_project_with_source_file_in_packages(folder_path):
    project_files = {
        "package.json": package_json_content_with_workspace,
        "packages/App.css": None,
        "packages/App.js": None,
        "packages/App.test.js": None,
        "packages/index.css": None,
        "packages/index.js": None,
        "packages/logo.svg": None,
        "packages/reportWebVitals.js": None,
        "packages/setupTests.js": None,
    }
    return create_project(folder_path, project_files)


def make_react_project_with_source_files_in_the_root_path(folder_path):
    project_files = {
        "package.json": simple_package_json_content,
        "App.css": None,
        "App.js": None,
        "App.test.js": None,
        "index.css": None,
        "index.js": None,
        "logo.svg": None,
        "reportWebVitals.js": None,
        "setupTests.js": None,
    }
    return create_project(folder_path, project_files)


def make_node_modules(folder_path):
    project_files = {
        "node_modules/nested/package.json": simple_package_json_content,
        "node_modules/nested/src/App.css": None,
        "node_modules/nested/src/App.js": None,
        "node_modules/nested/src/App.test.js": None,
        "node_modules/nested/src/index.css": None,
        "node_modules/nested/src/index.js": None,
        "node_modules/nested/src/logo.svg": None,
        "node_modules/nested/src/reportWebVitals.js": None,
        "node_modules/nested/src/setupTests.js": None,
    }
    return create_project(folder_path, project_files)


def make_2_react_projects_with_14_src_files(folder_path):
    folder = make_nested_react_project(folder_path)
    return make_react_project_with_7_src_files(folder)


def make_react_project_with_node_modules(folder_path):
    folder = make_node_modules(folder_path)
    return make_react_project_with_7_src_files(folder)


def make_web_vitals_dependency():
    return make_dependency("web-vitals", "^2.1.4")
