# ClarityAgent - Landing Page Analyzer

AI-powered landing page analyzer that combines Microsoft Clarity behavioral data with AI insights to optimize conversions.

## Features

- **Visual Analysis** - AI-powered layout and design review using screenshots
- **Behavioral Data** - Microsoft Clarity integration for user behavior metrics
- **Optimization Insights** - Actionable recommendations to improve conversions
- **Streamlit Dashboard** - Easy-to-use web interface

## Setup

1. Clone the repository:
```bash
git clone https://github.com/amitkadison/ClarityAgent.git
cd ClarityAgent
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
playwright install chromium
```

4. Configure environment:
```bash
cp .env.example .env
# Edit .env with your API keys
```

5. Run the app:
```bash
streamlit run app.py
```

## Configuration

| Variable | Description |
|----------|-------------|
| `CLARITY_PROJECT_ID` | Your Microsoft Clarity project ID |
| `CLARITY_API_TOKEN` | Clarity API token for data export |
| `OPENROUTER_API_KEY` | OpenRouter API key for AI analysis |

## Architecture

- `app.py` - Streamlit dashboard UI
- `agent.py` - AI analysis module (OpenRouter integration)
- `clarity_service.py` - Microsoft Clarity API integration
- `scraper.py` - Playwright-based screenshot capture

## License

MIT
