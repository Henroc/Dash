"""Async chart loading utilities with caching."""

import threading

# Module-level cache for created charts
_chart_cache = {}


def load_chart_async(container, chart_id, chart_fn, *args, **kwargs):
    """
    Load a chart asynchronously and update container when ready.
    Uses caching to avoid re-creation on subsequent calls.

    Args:
        container: ipyvuetify Container to update with the chart
        chart_id: Unique identifier for caching the chart
        chart_fn: Function that creates and returns the chart component
        *args, **kwargs: Arguments to pass to chart_fn

    Example:
        container = v.Container(children=[loading_spinner('Loading...')])
        load_chart_async(container, 'my_chart', create_my_chart, df)
    """
    # Check cache first - instant load for subsequent visits
    if chart_id in _chart_cache:
        container.children = [_chart_cache[chart_id]]
        return

    # Load in background thread
    def _load():
        try:
            chart = chart_fn(*args, **kwargs)
            _chart_cache[chart_id] = chart
            container.children = [chart]
        except Exception as e:
            # Show error message if chart creation fails
            import ipyvuetify as v
            error_card = v.Card(children=[
                v.CardText(class_='text-center pa-8', children=[
                    v.Icon(color='error', large=True, children=['mdi-alert-circle']),
                    v.Html(tag='p', class_='mt-4 error--text', children=[f'Error loading chart: {str(e)}'])
                ])
            ])
            container.children = [error_card]

    thread = threading.Thread(target=_load)
    thread.daemon = True  # Daemon thread won't prevent notebook shutdown
    thread.start()


def clear_chart_cache():
    """Clear all cached charts. Useful for forcing refresh."""
    _chart_cache.clear()


def get_cached_chart_ids():
    """Get list of currently cached chart IDs."""
    return list(_chart_cache.keys())
