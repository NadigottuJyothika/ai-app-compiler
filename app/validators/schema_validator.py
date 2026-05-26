def validate_config(config):

    errors = []

    if "database" not in config:
        errors.append("Missing database schema")

    if "apis" not in config:
        errors.append("Missing api schema")

    if "ui" not in config:
        errors.append("Missing ui schema")

    if "auth" not in config:
        errors.append("Missing auth schema")

    return {
        "valid": len(errors) == 0,
        "errors": errors
    }