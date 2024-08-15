from test.base_fixtures import create_project, make_dependency

from cplighthouse.plugins.stack_identification.angular.angular_identifiers import (
    AngularIdentifierPlugin,
)

simple_package_json_content = r"""
{
  "name": "polls",
  "version": "0.0.0",
  "scripts": {
    "ng": "ng",
    "start": "ng serve",
    "build": "ng build",
    "watch": "ng build --watch --configuration development",
    "test": "ng test"
  },
  "private": true,
  "dependencies": {
    "@angular/animations": "^16.0.0",
    "@angular/common": "^16.0.0",
    "@angular/compiler": "^16.0.0",
    "@angular/core": "^16.0.0",
    "@angular/forms": "^16.0.0",
    "@angular/platform-browser": "^16.0.0",
    "@angular/platform-browser-dynamic": "^16.0.0",
    "@angular/router": "^16.0.0",
    "rxjs": "~7.8.0",
    "tslib": "^2.3.0",
    "zone.js": "~0.13.0"
  },
  "devDependencies": {
    "@angular-devkit/build-angular": "^16.0.0",
    "@angular/cli": "~16.0.0",
    "@angular/compiler-cli": "^16.0.0",
    "@types/jasmine": "~4.3.0",
    "jasmine-core": "~4.6.0",
    "karma": "~6.4.0",
    "karma-chrome-launcher": "~3.2.0",
    "karma-coverage": "~2.2.0",
    "karma-jasmine": "~5.1.0",
    "karma-jasmine-html-reporter": "~2.0.0",
    "typescript": "~5.0.2"
  }
}
"""  # noqa

simple_angular_json_content = r"""
{
  "$schema": "./node_modules/@angular/cli/lib/config/schema.json",
  "version": 1,
  "newProjectRoot": "projects",
  "projects": {
    "polls": {
      "projectType": "application",
      "schematics": {},
      "root": "",
      "sourceRoot": "src",
      "prefix": "app",
      "architect": {
        "build": {
          "builder": "@angular-devkit/build-angular:browser",
          "options": {
            "outputPath": "dist/polls",
            "index": "src/index.html",
            "main": "src/main.ts",
            "polyfills": [
              "zone.js"
            ],
            "tsConfig": "tsconfig.app.json",
            "assets": [
              "src/favicon.ico",
              "src/assets"
            ],
            "styles": [
              "src/styles.css"
            ],
            "scripts": []
          },
          "configurations": {
            "production": {
              "budgets": [
                {
                  "type": "initial",
                  "maximumWarning": "500kb",
                  "maximumError": "1mb"
                },
                {
                  "type": "anyComponentStyle",
                  "maximumWarning": "2kb",
                  "maximumError": "4kb"
                }
              ],
              "outputHashing": "all"
            },
            "development": {
              "buildOptimizer": false,
              "optimization": false,
              "vendorChunk": true,
              "extractLicenses": false,
              "sourceMap": true,
              "namedChunks": true
            }
          },
          "defaultConfiguration": "production"
        },
        "serve": {
          "builder": "@angular-devkit/build-angular:dev-server",
          "configurations": {
            "production": {
              "browserTarget": "polls:build:production"
            },
            "development": {
              "browserTarget": "polls:build:development"
            }
          },
          "defaultConfiguration": "development"
        },
        "extract-i18n": {
          "builder": "@angular-devkit/build-angular:extract-i18n",
          "options": {
            "browserTarget": "polls:build"
          }
        },
        "test": {
          "builder": "@angular-devkit/build-angular:karma",
          "options": {
            "polyfills": [
              "zone.js",
              "zone.js/testing"
            ],
            "tsConfig": "tsconfig.spec.json",
            "assets": [
              "src/favicon.ico",
              "src/assets"
            ],
            "styles": [
              "src/styles.css"
            ],
            "scripts": []
          }
        }
      }
    }
  }
}
"""  # noqa

package_json_content_not_angular_react_and_node = r"""
{
  "name": "not_angular",
  "version": "0.0.0",
  "scripts": {
    "start": "node start",
    "build": "node build",
    "test": "node test"
  },
  "private": true,
  "dependencies": {
    "rxjs": "~7.8.0",
    "tslib": "^2.3.0",
    "zone.js": "~0.13.0"
  },
  "devDependencies": {
    "@types/jasmine": "~4.3.0",
    "jasmine-core": "~4.6.0",
    "karma": "~6.4.0",
    "karma-chrome-launcher": "~3.2.0",
    "karma-coverage": "~2.2.0",
    "karma-jasmine": "~5.1.0",
    "karma-jasmine-html-reporter": "~2.0.0",
    "typescript": "~5.0.2"
  }
}
"""  # noqa


malformed_package_json_content = r"""
{
  "name": "polls",
  "version": "0.0.0",
  "scripts
  "private": true,
  "dependencies": {
    "@angular/animations": "^16.0.0",
    "@angular/common": "^16.0.0",
    "@angular/compiler": "^16.0.0",
    "@angular/core": "^16.0.0",
    "@angular/forms": "^16.0.0",
    "@angular/platform-browser": "^16.0.0",
    "@angular/platform-browser-dynamic": "^16.0.0",
    "@angular/router": "^16.0.0",
    "rxjs": "~7.8.0",
    "tslib": "^2.3.0",
    "zone.js": "~0.13.0"
  },
  "devDependencies": {
    "@angular-devkit/build-angular": "^16.0.0",
    "@angular/cli": "~16.0.0",
    "@angular/compiler-cli": "^16.0.0",
    "@types/jasmine": "~4.3.0",
    "jasmine-core": "~4.6.0",
    "karma": "~6.4.0",
    "karma-chrome-launcher": "~3.2.0",
    "karma-coverage": "~2.2.0",
    "karma-jasmine": "~5.1.0",
    "karma-jasmine-html-reporter": "~2.0.0",
    "typescript": "~5.0.2"
  }
}
"""  # noqa


def get_angular_identifier():
    return AngularIdentifierPlugin()


def make_angular_project_with_13_src_files(folder_path):
    project_files = {
        "angular.json": simple_angular_json_content,
        "package.json": simple_package_json_content,
        "src/logo.ico": None,  # this file should not be counted as a source file
        "src/icon.png": None,  # neither should this one
        "src/main.ts": None,
        "src/index.html": None,
        "src/styles.css": None,
        "src/app/app.component.ts": None,
        "src/app/app.module.ts": None,
        "src/app/app.component.spec.ts": None,
        "src/app/app.component.html": None,
        "src/app/app.component.css": None,
        "src/app/app-routing.module.ts": None,
        "src/app/post-list/post-list.component.ts": None,
        "src/app/post-list/post-list.component.spec.ts": None,
        "src/app/post-list/post-list.component.css": None,
        "src/app/post-list/post-list.component.html": None,
    }
    return create_project(folder_path, project_files)


def make_nested_angular_project(folder_path):
    project_files = {
        "nested_app/angular.json": simple_angular_json_content,
        "nested_app/package.json": simple_package_json_content,
        "nested_app/src/main.ts": None,
        "nested_app/src/index.html": None,
        "nested_app/src/styles.css": None,
        "nested_app/src/app/app.component.ts": None,
        "nested_app/src/app/app.module.ts": None,
        "nested_app/src/app/app.component.spec.ts": None,
        "nested_app/src/app/app.component.html": None,
        "nested_app/src/app/app.component.css": None,
        "nested_app/src/app/app-routing.module.ts": None,
        "nested_app/src/app/post-list/post-list.component.ts": None,
        "nested_app/src/app/post-list/post-list.component.spec.ts": None,
        "nested_app/src/app/post-list/post-list.component.css": None,
        "nested_app/src/app/post-list/post-list.component.html": None,
    }
    folder = create_project(folder_path, project_files)
    return folder


def make_node_modules(folder_path):
    project_files = {
        "node_modules/nested_app/angular.json": simple_angular_json_content,
        "node_modules/nested_app/package.json": simple_package_json_content,
        "node_modules/nested_app/src/main.ts": None,
        "node_modules/nested_app/src/index.html": None,
        "node_modules/nested_app/src/styles.css": None,
        "node_modules/nested_app/src/app/app.component.ts": None,
        "node_modules/nested_app/src/app/app.module.ts": None,
        "node_modules/nested_app/src/app/app.component.spec.ts": None,
        "node_modules/nested_app/src/app/app.component.html": None,
        "node_modules/nested_app/src/app/app.component.css": None,
        "node_modules/nested_app/src/app/app-routing.module.ts": None,
        "node_modules/nested_app/src/app/post-list/post-list.component.ts": None,
        "node_modules/nested_app/src/app/post-list/post-list.component.spec.ts": None,
        "node_modules/nested_app/src/app/post-list/post-list.component.css": None,
        "node_modules/nested_app/src/app/post-list/post-list.component.html": None,
    }
    folder = create_project(folder_path, project_files)
    return folder


def make_generic_project_with_15_files(folder_path):
    project_files = {
        "package.json": package_json_content_not_angular_react_and_node,
        "src/logo.ico": None,
        "src/icon.png": None,
        "src/main.ts": None,
        "src/index.html": None,
        "src/styles.css": None,
        "src/app/app.component.ts": None,
        "src/app/app.module.ts": None,
        "src/app/app.component.spec.ts": None,
        "src/app/app.component.html": None,
        "src/app/app.component.css": None,
        "src/app/app-routing.module.ts": None,
        "src/app/post-list/post-list.component.ts": None,
        "src/app/post-list/post-list.component.spec.ts": None,
        "src/app/post-list/post-list.component.css": None,
        "src/app/post-list/post-list.component.html": None,
    }
    return create_project(folder_path, project_files)


def make_malformed_example(folder_path):
    project_files = {
        "package.json": malformed_package_json_content,
    }
    return create_project(folder_path, project_files)


def make_2_angular_projects_with_26_src_files(folder_path):
    folder = make_nested_angular_project(folder_path)
    return make_angular_project_with_13_src_files(folder)


def make_angular_project_with_node_modules(folder_path):
    folder = make_node_modules(folder_path)
    return make_angular_project_with_13_src_files(folder)


def make_generic_project_with_node_modules(folder_path):
    folder = make_node_modules(folder_path)
    return make_generic_project_with_15_files(folder)


def make_rxjs_dependency():
    return make_dependency("rxjs", "~7.8.0")
