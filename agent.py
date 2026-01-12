"""
AI Agent Module
Analyzes landing pages using AI (OpenRouter) or returns mock data for demo.
"""

import os
import json
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")

# Mock response for demo mode
MOCK_ANALYSIS = {
    "score": 62,
    "summary": "The page has good visual hierarchy but suffers from technical friction on mobile devices.",
    "persona_match": 72,
    "insights": [
        {
            "type": "critical",
            "title": "Fix Mobile Navigation",
            "description": "Clarity data shows 15% rage clicks on the menu button. It is too close to the edge.",
            "impact": "+8% CTR"
        },
        {
            "type": "warning",
            "title": "Reduce First Contentful Paint",
            "description": "Page loads in 4.2s on mobile. Users expect under 2.5s.",
            "impact": "+12% Retention"
        },
        {
            "type": "info",
            "title": "Add Progress Indicators",
            "description": "Multi-step forms lack visual progress feedback.",
            "impact": "+5% Completion"
        }
    ]
}


def is_mock_mode() -> bool:
    """Check if we should use mock mode (no real API key)."""
    return not OPENROUTER_API_KEY or OPENROUTER_API_KEY == "placeholder_for_later"


def analyze_landing_page(url: str, clarity_metrics: dict, screenshot_path: str = None) -> dict:
    """
    Analyzes a landing page using AI or returns mock data.

    Args:
        url: The URL being analyzed
        clarity_metrics: Dict with Clarity behavioral data
        screenshot_path: Path to page screenshot (optional)

    Returns:
        dict with analysis results including score, summary, and insights
    """

    # Mock mode - return hardcoded demo data
    if is_mock_mode():
        print("Running in mock mode (no OpenRouter API key)")
        return MOCK_ANALYSIS

    # Real AI mode - call OpenRouter API
    try:
        # Build the analysis prompt
        prompt = f"""Analyze this landing page for conversion optimization:

URL: {url}

Clarity Behavioral Data:
- Average Scroll Depth: {clarity_metrics.get('avg_scroll_depth', 'N/A')}%
- Dead Clicks: {clarity_metrics.get('dead_clicks', 'N/A')}%
- Rage Clicks: {clarity_metrics.get('rage_clicks', 'N/A')}%
- Time on Site: {clarity_metrics.get('time_on_site', 'N/A')} seconds
- Bounce Rate: {clarity_metrics.get('bounce_rate', 'N/A')}%

Provide your analysis in this exact JSON format:
{{
    "score": <0-100 overall score>,
    "summary": "<2 sentence summary>",
    "persona_match": <0-100 how well page matches target audience>,
    "insights": [
        {{
            "type": "critical|warning|info",
            "title": "<short title>",
            "description": "<detailed description>",
            "impact": "<expected improvement like +X% metric>"
        }}
    ]
}}

Focus on actionable insights based on the behavioral data. Include 3-5 insights."""

        headers = {
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://landing-page-analyzer.local",
            "X-Title": "Landing Page Analyzer"
        }

        payload = {
            "model": "anthropic/claude-3-haiku",
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "max_tokens": 1500,
            "temperature": 0.3
        }

        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers=headers,
            json=payload,
            timeout=30
        )

        if response.status_code == 200:
            result = response.json()
            content = result["choices"][0]["message"]["content"]

            # Parse JSON from response
            # Try to extract JSON if it's wrapped in markdown
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0]
            elif "```" in content:
                content = content.split("```")[1].split("```")[0]

            return json.loads(content.strip())
        else:
            print(f"OpenRouter API error {response.status_code}: {response.text}")
            return MOCK_ANALYSIS

    except json.JSONDecodeError as e:
        print(f"Failed to parse AI response: {e}")
        return MOCK_ANALYSIS
    except requests.RequestException as e:
        print(f"OpenRouter API request failed: {e}")
        return MOCK_ANALYSIS
    except Exception as e:
        print(f"Unexpected error in AI analysis: {e}")
        return MOCK_ANALYSIS


# For testing
if __name__ == "__main__":
    # Test with mock clarity data
    test_metrics = {
        "avg_scroll_depth": 25,
        "dead_clicks": 15,
        "rage_clicks": 12,
        "time_on_site": 45
    }

    result = analyze_landing_page("https://example.com", test_metrics)
    print(json.dumps(result, indent=2))
