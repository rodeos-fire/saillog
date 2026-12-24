# === Stage 80: Проверка типов ===
# Project: SailLog
from functools import wraps


def type_check(func):
    """Runtime type-checking decorator for public functions.

    Validates the types of positional and keyword arguments against the
    annotations declared on the wrapped function. Raises TypeError with a
    descriptive message when a mismatch is detected.
    """
    parameter_types = {
        name: annotation
        for name, annotation in func.__annotations__.items()
        if name not in ('return',)
    }

    @wraps(func)
    def wrapper(*args, **kwargs):
        if len(args) - 1 > len(parameter_types):
            expected = list(parameter_types.keys())
            raise TypeError(
                '{}() expected {} positional argument(s), got {}'.format(
                    func.__name__, len(parameter_types), len(args) - 1
                )
            )

        for index, (name, annotation) in enumerate(parameter_types.items()):
            value = args[index] if index < len(args) - 1 else kwargs[name]
            if not isinstance(value, annotation):
                raise TypeError(
                    '{}() argument "{}" has type {} but expected {}'.format(
                        func.__name__, name, type(value).__name__,
                        annotation.__name__ if hasattr(annotation, '__name__')
                        else annotation,
                    )
                )

        return func(*args, **kwargs)

    return wrapper
