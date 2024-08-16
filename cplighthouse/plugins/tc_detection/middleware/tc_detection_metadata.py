import json

from cplighthouse.core.abstract_layer import ProjectReportContainer, Resource
from cplighthouse.core.plugins.tc_detectors import SimpleTCDetectionProcessPlugin


class TCDetectionMetadataTracker(SimpleTCDetectionProcessPlugin):
    """Tracks the progress of the tc detection process and write it in a json"""

    PROJECT_REPORTS = "project_reports"

    def process_started(self, resource: Resource):
        cache = self.get_cache(resource)
        cache[self.PROJECT_REPORTS] = ProjectReportContainer()

    def tc_project_detection_ended(self, plugin, project, project_report, resource):
        self.cache_report(project_report, resource)

    def process_ended(self, resource: Resource):
        no_detected_tcs = "No technical challenges detected!"
        report_container = self.get_report_container(resource)
        if report_container.report_container:
            self.write_json(report_container, resource)
        else:
            resource.print_message(no_detected_tcs, "bold blue")

    def get_cache(self, resource: Resource):
        return resource.cache[self.plugin_name]

    def get_report_container(self, resource: Resource) -> ProjectReportContainer:
        cache = self.get_cache(resource)
        container = cache.get(self.PROJECT_REPORTS)
        return container

    def cache_report(self, project_report, resource: Resource):
        container = self.get_report_container(resource)
        container.accumulate(project_report)

    @staticmethod
    def write_json(report_container: ProjectReportContainer, resource: Resource):
        filename = resource.options["json_output"]
        message = f"TC Detection report generated in {filename}!"
        reports_dict = report_container.get_dict()
        with open(filename, "w", encoding="UTF-8") as json_file:
            json.dump(reports_dict, json_file, default=str, indent=4)
        resource.print_message(message, "bold blue")
