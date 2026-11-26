
"""Notification event management for VisionWell.

Uses configured comfort ranges, not medical thresholds.
Tracks changes in alert conditions to avoid repeated notifications.
"""

from recommendations import get_recommendations
from winotify import Notification, audio

def get_alerts(readings: dict[str, float] | None) -> list[dict[str, str]]:
    """Return only actual comfort-range warnings."""

    recommendations = get_recommendations(readings)

    return [
        item
        for item in recommendations
        if item["feature"] != "general"
    ]


def get_new_alerts(
    current_alerts: list[dict[str, str]],
    previous_active_features: set[str],
) -> tuple[list[dict[str, str]], set[str]]:
    """Identify newly active alerts and remember current alert conditions."""

    current_features = {
        item["feature"] for item in current_alerts
    }

    new_alerts = [
        item
        for item in current_alerts
        if item["feature"] not in previous_active_features
    ]

    return new_alerts, current_features


    
def send_desktop_notification(
    title: str,
    message: str,
) -> bool:
    """Send a Windows desktop notification.

    Returns True if the notification was submitted successfully.
    """

    try:
        notification = Notification(
            app_id="VisionWellDashboard",
            title=title,
            msg=message,
            duration="short",
        )

        notification.set_audio(audio.Default, loop=False)
        notification.show()
        return True

    except Exception as exc:
        print(f"Windows notification could not be sent: {exc}")
        return False