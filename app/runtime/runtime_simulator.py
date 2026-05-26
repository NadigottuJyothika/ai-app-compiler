def simulate_runtime(config):

    checks = []

    if "database" in config:
        checks.append("Database initialized")

    if "apis" in config:
        checks.append("APIs registered")

    if "ui" in config:
        checks.append("UI rendered")

    return {
        "success": True,
        "checks": checks
    }