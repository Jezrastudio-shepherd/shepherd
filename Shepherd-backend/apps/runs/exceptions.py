
class AppError(Exception):
    pass


class AbortError(AppError):
    pass


class TaskRunError(AppError):
    pass