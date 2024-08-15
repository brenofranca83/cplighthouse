import dataclasses

# If dataclass has __dict_factory_override__, use that instead of dict_factory
_asdict_inner_actual = dataclasses._asdict_inner  # pylint: disable=protected-access


def _asdict_inner(obj, dict_factory):
    if dataclasses._is_dataclass_instance(obj):  # pylint: disable=protected-access
        if getattr(obj, "__dict_factory_override__", None):
            user_dict = obj.__dict_factory_override__()

            for key, value in user_dict.items():  # in case of further nesting
                if dataclasses._is_dataclass_instance(  # pylint: disable=protected-access
                    value
                ):
                    user_dict[key] = _asdict_inner(value, dict_factory)
            return user_dict
    elif isinstance(obj, set):
        return list(_asdict_inner(v, dict_factory) for v in obj)
    return _asdict_inner_actual(obj, dict_factory)


dataclasses._asdict_inner = _asdict_inner  # pylint: disable=protected-access
asdict = dataclasses.asdict
