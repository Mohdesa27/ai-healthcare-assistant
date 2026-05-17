def check_severity(user_input):

    user_input = user_input.lower()

    severe = [
        "chest pain",
        "breathing issue",
        "shortness of breath"
    ]

    moderate = [
        "fever",
        "vomiting",
        "body pain",
        "cough"
    ]

    for symptom in severe:

        if symptom in user_input:
            return "🔴 Severe"

    for symptom in moderate:

        if symptom in user_input:
            return "🟠 Moderate"

    return "🟢 Mild"