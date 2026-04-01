# conftest.py

import pytest
from datetime import datetime
import os

def pytest_configure(config):
    # Create reports folder if not exists
    reports_dir = "reports"
    os.makedirs(reports_dir, exist_ok=True)

    # Generate timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    # Create report path
    report_path = os.path.join(reports_dir, f"report_{timestamp}.html")

    # Assign to pytest-html
    config.option.htmlpath = report_path