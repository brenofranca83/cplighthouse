from pathlib import Path
from typing import Generator, List
from xml.dom.minidom import Document, Element, Node, parseString

from cplighthouse.core.abstract_layer import Dependency
from cplighthouse.core.plugins.stack_identifiers import ProjectDataBuildProvider


class Maven(ProjectDataBuildProvider):
    def __init__(self, path: Path, source_folders: List[Path], content: str):
        document = parseString(content)
        project_name = self._extract_project_name(document)
        dependencies = self.extract_maven_dependencies(document)
        super().__init__(
            name=project_name,
            path=path,
            dependencies=dependencies,
            source_folders=source_folders,
        )

    def _extract_project_name(self, document: Document):
        group_id, artifact_id = "", ""
        for element in self._get_only_project_group_and_artifact_ids(document):
            match element:
                case Element(localName="groupId"):
                    group_id = self._extract_text_from_element(element)
                case Element(localName="artifactId"):
                    artifact_id = self._extract_text_from_element(element)
        name = self._get_name(artifact_id, group_id)
        return name

    def _get_only_project_group_and_artifact_ids(
        self, document: Document
    ) -> Generator[Element, None, None]:
        max_iterations = 2
        current_iteration = 0
        for element in document.documentElement.childNodes:
            match element:
                case Element(localName="groupId"):
                    current_iteration += 1
                    yield element
                case Element(localName="artifactId"):
                    current_iteration += 1
                    yield element
                case _:
                    if current_iteration == max_iterations:
                        break

    def _extract_text_from_element(self, element: Element):
        text = "".join([text.nodeValue for text in element.childNodes])
        return text

    def extract_maven_dependencies(self, document: Document) -> List[Dependency]:
        dependencies = []
        for element in self._dependency_elements(document):
            dependency = self._extract_project_dependency(element)
            dependencies.append(dependency)
        return dependencies

    def _dependency_elements(self, document):
        for item in document.documentElement.childNodes:
            if self._is_element(item, "dependencies"):
                for element in item.childNodes:
                    if self._is_element(element, "dependency"):
                        yield element
                break

    def _extract_project_dependency(self, element: Element) -> Dependency:
        group_id, artifact_id, version = "", "", ""
        for item in element.childNodes:
            match item:
                case Element(localName="groupId"):
                    group_id = self._extract_text_from_element(item)
                case Element(localName="artifactId"):
                    artifact_id = self._extract_text_from_element(item)
                case Element(localName="version"):
                    version = self._extract_text_from_element(item)
        name = self._get_name(artifact_id, group_id)
        dependency = Dependency(name=name, version=version)
        return dependency

    def _get_name(self, artifact_id, group_id):
        return f"{group_id}.{artifact_id}" if group_id else artifact_id

    def _is_element(self, item: Node, name: str):
        return isinstance(item, Element) and item.localName == name
