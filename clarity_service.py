"""
Microsoft Clarity Service
Fetches user behavior metrics from Clarity API with fallback to mock data.
"""

import os
import requests
from datetime import datetime, timedelta
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

CLARITY_API_TOKEN = os.getenv("CLARITY_API_TOKEN", "")
CLARITY_PROJECT_ID = os.getenv("CLARITY_PROJECT_ID", "")

# Mock data for demo/fallback
MOCK_CLARITY_DATA = {
    "avg_scroll_depth": 25,  # percentage
    "dead_clicks": 15,       # percentage
    "rage_clicks": 12,       # percentage
    "time_on_site": 45,      # seconds
    "total_sessions": 1250,
    "bounce_rate": 68,       # percentage
    "source": "mock"
}


def get_clarity_metrics(url: str = None) -> dict:
    """
    Fetches Clarity metrics for the project.
    Falls back to mock data if API fails or returns empty data.

    Args:
        url: Optional URL to filter metrics (not always supported by API)

    Returns:
        dict with Clarity metrics
    """

    # Check if we have valid credentials
    if not CLARITY_API_TOKEN or not CLARITY_PROJECT_ID:
        print("Clarity credentials not configured, using mock data")
        return MOCK_CLARITY_DATA

    try:
        # Clarity Data Export API endpoint
        api_url = f"https://www.clarity.ms/export-data/api/v1/project/{CLARITY_PROJECT_ID}/data"

        # Date range: last 3 days
        end_date = datetime.now()
        start_date = end_date - timedelta(days=3)

        headers = {
            "Authorization": f"Bearer {CLARITY_API_TOKEN}",
            "Content-Type": "application/json"
        }

        params = {
            "startDate": start_date.strftime("%Y-%m-%d"),
            "endDate": end_date.strftime("%Y-%m-%d")
        }

        response = requests.get(api_url, headers=headers, params=params, timeout=10)

        if response.status_code == 200:
            data = response.json()

            # Check if we got meaningful data
            if data and len(data) > 0:
                # Parse and return real Clarity data
                # Note: Actual structure depends on Clarity API response
                return {
                    "avg_scroll_depth": data.get("scrollDepth", 25),
                    "dead_clicks": data.get("deadClicks", 15),
                    "rage_clicks": data.get("rageClicks", 12),
                    "time_on_site": data.get("avgSessionDuration", 45),
                    "total_sessions": data.get("totalSessions", 1250),
                    "bounce_rate": data.get("bounceRate", 68),
                    "source": "clarity_api"
                }
            else:
                print("Clarity API returned empty data, using mock data")
                return MOCK_CLARITY_DATA

        else:
            print(f"Clarity API error {response.status_code}, using mock data")
            return MOCK_CLARITY_DATA

    except requests.RequestException as e:
        print(f"Clarity API request failed: {e}, using mock data")
        return MOCK_CLARITY_DATA
    except Exception as e:
        print(f"Unexpected error: {e}, using mock data")
        return MOCK_CLARITY_DATA


# For testing
if __name__ == "__main__":
    metrics = get_clarity_metrics()
    print("Clarity Metrics:")
    for key, value in metrics.items():
        print(f"  {key}: {value}")
