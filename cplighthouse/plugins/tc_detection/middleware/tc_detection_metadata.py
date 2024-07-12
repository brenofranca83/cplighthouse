import json

from cplighthouse.core.abstract_layer import Resource
from cplighthouse.core.plugins.tc_detectors import SimpleTCDetectionProcessPlugin


class TCDetectionMetadataTracker(SimpleTCDetectionProcessPlugin):
    PROJECT_REPORTS = "project_reports"

    def process_started(self, resource: Resource):
        cache = self.get_cache(resource)
        cache[self.PROJECT_REPORTS] = []

    def tc_project_detection_ended(self, plugin, project, project_report, resource):
        self.cache_report(project_report, resource)

    def process_ended(self, resource: Resource):
        no_detected_tcs = "No technical challenges detected!"
        project_reports = self.get_reports(resource)
        if project_reports:
            self.write_json(project_reports, resource)
        else:
            resource.print_message(no_detected_tcs, "bold blue")

    def get_cache(self, resource: Resource):
        return resource.cache[self.plugin_name]

    def get_reports(self, resource: Resource):
        cache = self.get_cache(resource)
        return cache.get(self.PROJECT_REPORTS)

    def cache_report(self, project_report, resource: Resource):
        cache_list: list = self.get_reports(resource)
        cache_list.append(project_report)

    @staticmethod
    def write_json(reports, resource):
        filename = resource.options["json_output"]
        message = f"TC Detection report generated in {filename}!"
        with open(filename, "w", encoding="UTF-8") as json_file:
            json.dump(reports, json_file, default=str, indent=4)
        resource.print_message(message, "bold blue")
