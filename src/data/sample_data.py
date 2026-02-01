"""Sample data generators for testing and demos."""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta


def generate_timeseries_data(
    start_date: str = '2024-01-01',
    periods: int = 30,
    freq: str = 'D',
    seed: int = 42,
    include_categories: bool = True
) -> pd.DataFrame:
    """
    Generate sample timeseries data.

    Args:
        start_date: Start date string
        periods: Number of periods
        freq: Frequency ('D'=daily, 'W'=weekly, 'M'=monthly)
        seed: Random seed for reproducibility
        include_categories: If True, add Region and Product columns

    Returns:
        pd.DataFrame: Sample timeseries data
    """
    np.random.seed(seed)
    dates = pd.date_range(start_date, periods=periods, freq=freq)

    df = pd.DataFrame({
        'Date': dates,
        'Revenue': np.random.randint(1000, 5000, periods),
        'Users': np.random.randint(100, 500, periods),
        'Conversion': np.random.uniform(2, 8, periods).round(2)
    })

    if include_categories:
        # Add categorical columns for filtering
        regions = ['North', 'South', 'East', 'West']
        products = ['Product A', 'Product B', 'Product C']

        df['Region'] = np.random.choice(regions, size=periods)
        df['Product'] = np.random.choice(products, size=periods)

    return df


def generate_metrics() -> dict:
    """
    Generate sample metric data for cards.

    Returns:
        dict: Dictionary of metric data
    """
    return {
        'total_revenue': '$127,430',
        'active_users': '8,234',
        'conversion_rate': '4.8%',
        'new_signups': '342'
    }


def generate_activity_feed() -> list:
    """
    Generate sample activity feed items.

    Returns:
        list: List of activity items
    """
    return [
        {
            'icon': 'mdi-check-circle',
            'color': 'success',
            'title': 'New user registered',
            'subtitle': '2 minutes ago'
        },
        {
            'icon': 'mdi-cash-multiple',
            'color': 'success',
            'title': 'Payment received: $1,234',
            'subtitle': '15 minutes ago'
        },
        {
            'icon': 'mdi-alert-circle',
            'color': 'warning',
            'title': 'Server load high',
            'subtitle': '1 hour ago'
        }
    ]
