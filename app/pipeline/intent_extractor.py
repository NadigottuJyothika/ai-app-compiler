def extract_intent(prompt):
    text = prompt.lower()

    # normalize spaces and hyphens
    text = text.replace("-", "").replace(" ", "")

    if "ecommerce" in text:
        app_type = "ecommerce"
        features = ["product listing", "cart", "checkout", "payment"]

    elif "crm" in text:
        app_type = "crm"
        features = ["login", "dashboard", "analytics"]

    elif "chat" in text:
        app_type = "chat app"
        features = ["real-time messaging", "authentication"]

    else:
        app_type = "webapp"
        features = ["login", "dashboard"]

    return {
        "app_type": app_type,
        "features": features,
        "raw_prompt": prompt
    }