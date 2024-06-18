from cplighthouse.core.abstract_layer import Resource
from cplighthouse.core.plugins.base import Plugin
from cplighthouse.core.plugins.tc_detectors import SimpleTCDetectionProcessPlugin


class TCDetectionMetadataTracker(SimpleTCDetectionProcessPlugin):
    TC_CACHE = "detected_tcs"

    def process_ended(self, resource: Resource):
        no_detected_tcs = "[bold blue]No technical challenges detected![/bold blue]"
        cache = resource.cache[self.plugin_name]
        detected_tc_list = cache.get(self.TC_CACHE)
        if not detected_tc_list:
            resource.print_message_in_console(no_detected_tcs)

    def plugin_ended(self, plugin: Plugin, resource: Resource):
        pass

    def plugin_started(self, plugin: Plugin, resource: Resource):
        pass
