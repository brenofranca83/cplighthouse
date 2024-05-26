class CPLightHouseException(Exception):
    pass


class StackNotFoundException(CPLightHouseException):
    pass


class OperationCanceled(CPLightHouseException):
    pass
