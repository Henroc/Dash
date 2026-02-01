"""
Data-Level Caching Utilities

Provides caching for filtered datasets to optimize Mode 2 filtering.
"""

from typing import Callable, Any, Tuple
import pandas as pd


# Module-level data cache
_data_cache = {}


def cache_data(data_id: str, data: Any) -> None:
    """
    Cache processed data.

    Args:
        data_id: Unique identifier for this data
        data: Data to cache (typically a DataFrame)
    """
    _data_cache[data_id] = data


def get_cached_data(data_id: str) -> Any:
    """
    Get cached data.

    Args:
        data_id: Unique identifier for cached data

    Returns:
        Cached data if found, None otherwise
    """
    return _data_cache.get(data_id)


def filter_and_cache_data(
    data_id: str,
    df: pd.DataFrame,
    filter_fn: Callable,
    *args
) -> pd.DataFrame:
    """
    Apply filter function to DataFrame and cache result.

    Args:
        data_id: Base identifier for this dataset
        df: Source DataFrame
        filter_fn: Function that takes (df, *args) and returns filtered df
        *args: Arguments to pass to filter_fn

    Returns:
        Filtered DataFrame
    """
    # Create cache key that includes filter state
    cache_key = f"{data_id}:{hash(str(args))}"

    # Check cache first
    cached = get_cached_data(cache_key)
    if cached is not None:
        return cached

    # Apply filter and cache result
    filtered_df = filter_fn(df, *args)
    cache_data(cache_key, filtered_df)

    return filtered_df


def clear_data_cache() -> None:
    """Clear all cached data."""
    global _data_cache
    _data_cache = {}


def get_cache_info() -> dict:
    """
    Get information about cached data.

    Returns:
        Dict with cache statistics
    """
    return {
        'cache_size': len(_data_cache),
        'cache_keys': list(_data_cache.keys())
    }
