# Async Chart Loading Guide

## Overview

The dashboard now supports progressive parallel chart loading with visual feedback. Charts load asynchronously in the background while showing loading spinners, and are cached for instant subsequent loads.

## Quick Start

### Basic Usage

```python
from src.components.loading import loading_spinner
from src.utils.chart_loader import load_chart_async
from src.components.charts import chart_card, line_chart

# 1. Create a container with a loading spinner
chart_container = v.Container(children=[
    loading_spinner('Loading revenue chart...')
])

# 2. Load the chart asynchronously
load_chart_async(
    chart_container,           # Container to update
    'revenue_chart',          # Unique cache ID
    lambda: chart_card(       # Function that creates the chart
        line_chart(df['Date'], df['Revenue'], 'Revenue', 'Date', 'Revenue ($)')
    )
)

# 3. Add container to your layout
layout = v.Container(children=[chart_container])
```

### Loading Multiple Charts in Parallel

```python
# Create containers for each chart
revenue_container = v.Container(children=[loading_spinner('Loading revenue...')])
users_container = v.Container(children=[loading_spinner('Loading users...')])

# Start both loading simultaneously
load_chart_async(revenue_container, 'revenue', lambda: create_revenue_chart())
load_chart_async(users_container, 'users', lambda: create_users_chart())

# Charts will appear progressively as they complete
layout = v.Row(children=[
    v.Col(cols=6, children=[revenue_container]),
    v.Col(cols=6, children=[users_container])
])
```

## API Reference

### `loading_spinner(message, size)`

Creates a loading spinner component.

**Parameters:**
- `message` (str): Text to display below the spinner (default: 'Loading...')
- `size` (int): Size of the spinner in pixels (default: 64)

**Returns:** `v.Card` with centered spinner and message

**Example:**
```python
spinner = loading_spinner('Loading data...', size=48)
```

### `load_chart_async(container, chart_id, chart_fn, *args, **kwargs)`

Loads a chart asynchronously in a background thread.

**Parameters:**
- `container`: ipyvuetify Container to update when chart is ready
- `chart_id` (str): Unique identifier for caching the chart
- `chart_fn`: Function that creates and returns the chart component
- `*args, **kwargs`: Arguments to pass to chart_fn

**Behavior:**
- Checks cache first - if chart_id exists, loads instantly
- Otherwise, creates chart in background thread
- Updates container when chart is ready
- Caches result for future use

**Example:**
```python
load_chart_async(
    container,
    'my_chart',
    create_chart_function,
    arg1,
    arg2,
    kwarg1=value1
)
```

### `clear_chart_cache()`

Clears all cached charts. Useful for forcing a refresh.

**Example:**
```python
from src.utils.chart_loader import clear_chart_cache

# Clear cache and reload charts
clear_chart_cache()
```

### `get_cached_chart_ids()`

Returns list of currently cached chart IDs.

**Example:**
```python
from src.utils.chart_loader import get_cached_chart_ids

cached_ids = get_cached_chart_ids()
print(f"Cached charts: {cached_ids}")
```

## Patterns and Best Practices

### Pattern 1: Simple Chart Loading

```python
def analytics_page():
    container = v.Container(children=[loading_spinner('Loading...')])

    load_chart_async(
        container,
        'analytics_chart',
        lambda: chart_card(create_my_chart())
    )

    return v.Container(children=[container])
```

### Pattern 2: Multiple Charts with Unique Cache IDs

```python
def dashboard_page():
    # Create separate containers
    containers = {
        'revenue': v.Container(children=[loading_spinner('Loading revenue...')]),
        'users': v.Container(children=[loading_spinner('Loading users...')]),
        'conversion': v.Container(children=[loading_spinner('Loading conversion...')])
    }

    # Load all charts in parallel
    load_chart_async(containers['revenue'], 'revenue', create_revenue_chart)
    load_chart_async(containers['users'], 'users', create_users_chart)
    load_chart_async(containers['conversion'], 'conversion', create_conversion_chart)

    # Layout with all containers
    return v.Container(children=[
        v.Row(children=[
            v.Col(cols=4, children=[containers['revenue']]),
            v.Col(cols=4, children=[containers['users']]),
            v.Col(cols=4, children=[containers['conversion']])
        ])
    ])
```

### Pattern 3: Chart with Data Fetching

```python
def fetch_and_create_chart():
    """Fetch data and create chart."""
    # This runs in background thread, so blocking operations are OK
    data = fetch_data_from_api()  # Can be synchronous

    # Or use asyncio for async operations
    import asyncio
    data = asyncio.run(fetch_data_async())

    # Create and return chart
    return chart_card(line_chart(data['x'], data['y'], 'My Chart', 'X', 'Y'))

# Load asynchronously
load_chart_async(container, 'api_chart', fetch_and_create_chart)
```

### Pattern 4: Error Handling

```python
def create_chart_with_error_handling():
    """Chart creation with custom error handling."""
    try:
        data = load_data()
        if data is None:
            raise ValueError("No data available")
        return chart_card(line_chart(data['x'], data['y'], 'Chart', 'X', 'Y'))
    except Exception as e:
        # Return custom error card
        return v.Card(children=[
            v.CardTitle(children=['Error']),
            v.CardText(children=[str(e)])
        ])

load_chart_async(container, 'chart', create_chart_with_error_handling)
```

## Cache Management

### When Charts Are Cached

- First time a chart_id is loaded, it's created and cached
- Subsequent loads with the same chart_id use the cached version
- Cache persists until notebook kernel restarts

### When to Clear Cache

```python
# Clear cache when:
# - Data has been updated
# - User clicks a "Refresh" button
# - Switching between different datasets

clear_chart_cache()
```

### Selective Cache Clearing

Currently, you can only clear all charts. To refresh a specific chart:

```python
# Option 1: Clear all and let charts reload
clear_chart_cache()

# Option 2: Use a different cache ID
# Instead of 'revenue_chart', use 'revenue_chart_v2'
```

## Performance Tips

### 1. Use Unique Cache IDs

```python
# Good: Unique IDs for different charts
load_chart_async(c1, 'revenue_monthly', ...)
load_chart_async(c2, 'revenue_yearly', ...)

# Bad: Same ID for different charts
load_chart_async(c1, 'chart', ...)  # Will use cached version
load_chart_async(c2, 'chart', ...)  # Same cache, wrong chart!
```

### 2. Keep Chart Functions Light

```python
# Good: Lightweight lambda
load_chart_async(
    container,
    'chart',
    lambda: chart_card(line_chart(df['x'], df['y'], 'Title', 'X', 'Y'))
)

# Avoid: Heavy processing in lambda
load_chart_async(
    container,
    'chart',
    lambda: process_huge_dataset_and_create_chart()  # Better to do this before
)
```

### 3. Parallel Loading for Independence

```python
# Load independent charts in parallel
load_chart_async(c1, 'chart1', create_chart1)  # Starts immediately
load_chart_async(c2, 'chart2', create_chart2)  # Starts immediately
# Both run simultaneously, UI shows each as ready
```

## Troubleshooting

### Charts Don't Appear

**Problem:** Container shows spinner forever

**Solutions:**
1. Check chart creation function doesn't raise exceptions
2. Verify chart_fn returns a valid ipyvuetify component
3. Check console for error messages

### Charts Load Multiple Times

**Problem:** Same chart appears to load repeatedly

**Solutions:**
1. Ensure chart_id is consistent across calls
2. Don't call `clear_chart_cache()` unnecessarily
3. Check if chart_id is unique per chart

### Layout Issues

**Problem:** Charts overflow or have sizing issues

**Solutions:**
1. Ensure chart has proper height parameter
2. Wrap in v.Col with appropriate cols parameter
3. Use responsive cols: `cols=12, md=6`

## Examples

See the implementation in:
- `dashboards/example_dashboard.ipynb` - Full dashboard with async loading
- `dashboards/test_dashboard.ipynb` - Simple test case
- `test_async_loading.py` - Unit test examples
