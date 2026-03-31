def calculate_health_score(avg_sleep, avg_screen, avg_spending):
    score = 50

    # 🧠 Sleep Score
    sleep_score = (
        25 if avg_sleep >= 7 else
        15 if avg_sleep >= 6 else
        5 if avg_sleep >= 5 else
        -15
    )

    # 📱 Screen Score
    screen_score = (
        25 if avg_screen <= 4 else
        15 if avg_screen <= 6 else
        5 if avg_screen <= 8 else
        -15
    )

    # 💸 Spending Score
    spending_score = (
        25 if avg_spending < 2000 else
        15 if avg_spending < 4000 else
        5 if avg_spending < 6000 else
        -15
    )

    score += sleep_score + screen_score + spending_score

    return max(0, min(100, score))


def classify_user(avg_sleep, avg_spending, avg_screen):
    score = calculate_health_score(avg_sleep, avg_screen, avg_spending)

    if score >= 80:
        return "Optimal Lifestyle"
    elif score >= 60:
        return "Healthy User"
    elif score >= 40:
        return "Balanced User"
    elif score >= 25:
        return "Unhealthy Lifestyle"
    else:
        return "High Risk User"


def generate_alerts(avg_sleep, avg_screen, avg_spending, predicted_mood):
    alerts = []

    if avg_sleep < 5:
        alerts.append("⚠️ Poor Sleep Detected")

    if avg_screen > 8:
        alerts.append("📱 Excessive Screen Usage")

    if avg_spending > 6000:
        alerts.append("💸 High Spending Pattern")

    if predicted_mood < 3:
        alerts.append("😔 Mood Drop Risk")

    return alerts or ["✅ No Critical Risks"]


def generate_insights(avg_sleep, avg_screen, avg_spending):
    insights = []

    if avg_sleep < 6:
        insights.append("Try to maintain at least 6–7 hours of sleep daily.")

    if avg_screen > 6:
        insights.append("Consider reducing screen time to improve focus and health.")

    if avg_spending > 4000:
        insights.append("Track expenses to improve financial stability.")

    if avg_sleep >= 7 and avg_screen < 5 and avg_spending < 3000:
        insights.append("Excellent lifestyle balance! Keep it consistent.")

    return insights