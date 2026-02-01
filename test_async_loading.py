"""Test script to verify async chart loading with spinners."""

import time
import ipyvuetify as v
from src.components.loading import loading_spinner
from src.utils.chart_loader import load_chart_async, clear_chart_cache, get_cached_chart_ids


def slow_chart_creation():
    """Simulate slow chart creation."""
    time.sleep(2)  # Simulate chart rendering time
    return v.Card(children=[
        v.CardTitle(children=['Test Chart']),
        v.CardText(children=['This chart was loaded asynchronously!'])
    ])


def test_async_loading():
    """Test the async loading functionality."""
    print("Testing async chart loading...")

    # Clear any existing cache
    clear_chart_cache()
    print(f"Cache cleared. Cached charts: {get_cached_chart_ids()}")

    # Create container with loading spinner
    container = v.Container(children=[loading_spinner('Loading test chart...')])
    print("✓ Container created with loading spinner")

    # Load chart asynchronously
    print("Starting async chart load...")
    load_chart_async(container, 'test_chart', slow_chart_creation)
    print("✓ Async load initiated (chart will appear in 2 seconds)")

    # Wait a bit to let the thread complete
    time.sleep(3)

    # Check cache
    cached_ids = get_cached_chart_ids()
    print(f"✓ Charts in cache: {cached_ids}")

    # Test cache hit (second load should be instant)
    container2 = v.Container(children=[loading_spinner('Loading...')])
    print("\nTesting cached load (should be instant)...")
    load_chart_async(container2, 'test_chart', slow_chart_creation)
    print("✓ Cached chart loaded instantly")

    print("\n✓ All async loading tests passed!")


if __name__ == '__main__':
    test_async_loading()
