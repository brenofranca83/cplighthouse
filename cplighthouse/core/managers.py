from collections import defaultdict
from contextlib import nullcontext
from dataclasses import dataclass, field
from functools import partial
from typing import ContextManager, List

from cplighthouse.core.stack_identifiers import IdentificationProcessPlugin

default_dict_of_dicts = partial(defaultdict, dict)


@dataclass
class MiddlewareDispatcher:
    context_manager: ContextManager = field(default_factory=nullcontext)
    middlewares: List[IdentificationProcessPlugin] = field(default_factory=list)

    context_manager_obj: ContextManager = field(init=False)
    resources: defaultdict = field(default_factory=default_dict_of_dicts, init=False)

    def __getattr__(self, method_name):
        def middleware_method_notification_with_resource(*args, **kwargs):
            args += (self.context_manager_obj, self.resources)
            for middleware in self.middlewares:
                if hasattr(middleware, method_name):
                    getattr(middleware, method_name)(*args, **kwargs)

        return middleware_method_notification_with_resource

    def __enter__(self):
        self.context_manager_obj = self.context_manager.__enter__()
        self.process_started()
        return self

    def __exit__(self, *args):
        self.process_ended()
        self.context_manager.__exit__(*args)
