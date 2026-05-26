def repair_config(config, errors):

    if "database" not in config:
        config["database"] = {}

    if "apis" not in config:
        config["apis"] = []

    if "ui" not in config:
        config["ui"] = {}

    if "auth" not in config:
        config["auth"] = {}

    return config