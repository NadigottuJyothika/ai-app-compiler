def generate_schema(architecture):

    config = {
        "database": {
            "tables": [
                {
                    "name": "users",
                    "fields": [
                        {"name": "id", "type": "integer"},
                        {"name": "email", "type": "string"},
                        {"name": "password", "type": "string"}
                    ]
                }
            ]
        },

        "apis": [
            {
                "path": "/login",
                "method": "POST"
            }
        ],

        "ui": {
            "pages": [
                {
                    "name": "dashboard",
                    "components": ["navbar", "sidebar"]
                }
            ]
        },

        "auth": {
            "roles": ["admin", "user"]
        }
    }

    return config