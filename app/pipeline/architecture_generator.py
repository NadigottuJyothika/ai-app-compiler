def generate_architecture(intent: dict):
    app_type = intent.get("app_type", "web app")

    features = intent.get("features", [])

    return {
        "app_type": app_type,
        "features": features,
        "architecture": {
            "frontend": "React",
            "backend": "FastAPI",
            "database": "PostgreSQL",
            "auth": "JWT",
            "deployment": "Docker"
        }
    }