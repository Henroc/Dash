# Plan: Dynamic Chart Filtering with Dual-Mode Caching Strategy

## Overview

Implement dynamic chart filtering with checkboxes that supports both category/series filtering and data point filtering, while maintaining instant updates and working intelligently with the existing caching system.

## User Requirements

- **Both filter types**: Category/series filtering (show/hide entire series) AND data point filtering (filter individual points)
- **Medium scale**: 6-15 filter categories
- **Instant updates**: No loading spinners on filter changes
- **Cache compatibility**: Work with existing async chart loading and caching

## Solution: Dual-Mode Filtering Strategy

### Strategy Overview

Implement **two distinct filtering modes** optimized for their use cases:

1. **Category/Series Filtering** (Mode 1: Client-Side)
   - Use Plotly FigureWidget trace visibility manipulation
   - Instant updates by toggling `trace.visible` property
   - No chart regeneration needed
   - Works with existing cache (cache full chart once)

2. **Data Point Filtering** (Mode 2: Smart Cache Bypass)
   - Pre-filter data before chart creation
   - Use modified cache keys that include filter state
   - Optimize with data-level caching to minimize recreation
   - Async loading with minimal spinner time

### Key Insight: Two-Tier Caching

```
┌─────────────────────────────────────────┐
│  Data Cache (filtered datasets)        │  ← Cache filtered data
│  Key: 'data_revenue_2024_ProductA,B'   │
└─────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────┐
│  Chart Cache (rendered charts)         │  ← Cache rendered charts
│  Key: 'revenue_chart'                  │
└─────────────────────────────────────────┘
```

## Implementation Plan

### Phase 1: Filter Component Infrastructure

**File**: `src/components/filters.py` (NEW)

Create reusable filter components:

```python
def filter_checkbox_group(categories, on_change_callback, label='Filter by Category'):
    """
    Create checkbox group for filtering.

    Args:
        categories: List of category names
        on_change_callback: Function called with (widget, event, data) on change
        label: Filter group label

    Returns:
        v.Card with checkboxes
    """
    checkboxes = []
    for category in categories:
        checkbox = v.Checkbox(
            label=category,
            v_model=True,  # Initially checked
            value=category,
            class_='ml-2'
        )
        checkbox.on_event('change', on_change_callback)
        checkboxes.append(checkbox)

    return v.Card(
        elevation=2,
        class_='pa-4',
        children=[
            v.CardTitle(children=[label]),
            v.CardText(children=checkboxes)
        ]
    ), checkboxes
```

**Additional helper functions**:
- `get_selected_values(checkboxes)` - Extract selected values from checkbox list
- `filter_data_by_categories(df, category_col, selected_categories)` - Filter DataFrame helper

### Phase 2: Client-Side Category Filtering (Mode 1)

**File**: `src/components/charts.py` (MODIFY)

Add trace-based multi-series chart creation:

```python
def multi_series_chart(
    x_data,
    y_data_dict,
    title,
    x_label,
    y_label,
    chart_type='line',
    height=400
):
    """
    Create chart with multiple series as separate traces.
    Each series can be toggled via trace.visible property.

    Args:
        x_data: Shared x-axis data
        y_data_dict: Dict of {series_name: y_data_list}
        chart_type: 'line', 'bar', or 'scatter'

    Returns:
        go.Figure with separate trace per series
    """
    fig = go.Figure()

    # Add each series as a separate trace
    for series_name, y_data in y_data_dict.items():
        if chart_type == 'line':
            trace = go.Scatter(
                x=x_data,
                y=y_data,
                mode='lines+markers',
                name=series_name,
                visible=True  # Initially visible
            )
        elif chart_type == 'bar':
            trace = go.Bar(
                x=x_data,
                y=y_data,
                name=series_name,
                visible=True
            )
        # ... other chart types

        fig.add_trace(trace)

    # Layout configuration
    fig.update_layout(
        title=title,
        xaxis_title=x_label,
        yaxis_title=y_label,
        height=height,
        showlegend=True,
        hovermode='x unified'
    )

    return fig
```

**Integration pattern**:

```python
def create_filterable_category_chart(container, chart_id, x_data, y_data_dict, title):
    """
    Create chart with category filtering using client-side trace manipulation.
    """
    # Create filter panel
    categories = list(y_data_dict.keys())
    filter_panel, checkboxes = filter_checkbox_group(
        categories,
        None,  # Will set handler after chart creation
        label='Select Categories'
    )

    # Create chart container
    chart_container = v.Container(children=[loading_spinner('Loading chart...')])

    # Load chart async (cache this)
    def create_chart():
        fig = multi_series_chart(x_data, y_data_dict, title, 'Date', 'Value')
        figure_widget = go.FigureWidget(fig)

        # Connect filter handler to manipulate this specific figure_widget
        def on_filter_change(widget, event, data):
            selected = get_selected_values(checkboxes)
            # Update trace visibility
            for trace in figure_widget.data:
                trace.visible = trace.name in selected

        # Attach handler to each checkbox
        for cb in checkboxes:
            cb.on_event('change', on_filter_change)

        return chart_card(fig, title)

    load_chart_async(chart_container, chart_id, create_chart)

    # Return layout with filter + chart
    return v.Row(children=[
        v.Col(cols=12, md=3, children=[filter_panel]),
        v.Col(cols=12, md=9, children=[chart_container])
    ])
```

**Key behavior**:
- Chart created once with all series
- Cached normally with existing `chart_id`
- Filter checkboxes manipulate `figure_widget.data[i].visible`
- Instant updates (< 10ms)
- No chart regeneration

### Phase 3: Data Point Filtering (Mode 2)

**File**: `src/utils/data_cache.py` (NEW)

Create data-level caching to optimize filtering:

```python
# Module-level data cache
_data_cache = {}

def cache_data(data_id, data):
    """Cache processed data."""
    _data_cache[data_id] = data

def get_cached_data(data_id):
    """Get cached data."""
    return _data_cache.get(data_id)

def filter_and_cache_data(data_id, df, filter_fn, *args):
    """
    Apply filter function to DataFrame and cache result.

    Args:
        data_id: Unique identifier for this filtered dataset
        df: Source DataFrame
        filter_fn: Function that takes (df, *args) and returns filtered df
        *args: Arguments to pass to filter_fn

    Returns:
        Filtered DataFrame
    """
    cache_key = f"{data_id}:{hash(str(args))}"

    if cache_key in _data_cache:
        return _data_cache[cache_key]

    filtered_df = filter_fn(df, *args)
    _data_cache[cache_key] = filtered_df
    return filtered_df

def clear_data_cache():
    """Clear all cached data."""
    _data_cache.clear()
```

**File**: `src/components/charts.py` (MODIFY)

Add data-filter-aware chart creation:

```python
def create_filterable_data_chart(
    container,
    chart_id,
    df,
    filter_options,
    chart_fn,
    filter_col='category'
):
    """
    Create chart with data point filtering.

    Args:
        container: Container to place the chart + filters
        chart_id: Base chart ID for caching
        df: Source DataFrame
        filter_options: List of filter values (e.g., ['Product A', 'Product B'])
        chart_fn: Function that takes filtered_df and returns chart
        filter_col: Column name to filter on
    """
    from src.utils.data_cache import filter_and_cache_data

    # Create chart container
    chart_container = v.Container(children=[loading_spinner('Loading chart...')])

    # Create filter panel
    filter_panel, checkboxes = filter_checkbox_group(
        filter_options,
        None,  # Set handler below
        label='Filter Data'
    )

    # Filter change handler
    def on_filter_change(widget, event, data):
        selected = get_selected_values(checkboxes)

        # Filter data (with caching)
        def filter_fn(df, categories):
            return df[df[filter_col].isin(categories)]

        filtered_df = filter_and_cache_data(
            f'{chart_id}_data',
            df,
            filter_fn,
            tuple(sorted(selected))  # Hashable
        )

        # Create chart with filtered data
        # Use modified cache key to cache different filter states
        filter_state_key = f"{chart_id}:{'_'.join(sorted(selected))}"

        # Show spinner briefly
        chart_container.children = [loading_spinner('Updating...')]

        # Load chart async
        load_chart_async(
            chart_container,
            filter_state_key,
            lambda: chart_fn(filtered_df)
        )

    # Attach handler to checkboxes
    for cb in checkboxes:
        cb.on_event('change', on_filter_change)

    # Initial load with all data
    on_filter_change(None, None, None)

    # Return layout
    return v.Row(children=[
        v.Col(cols=12, md=3, children=[filter_panel]),
        v.Col(cols=12, md=9, children=[chart_container])
    ])
```

**Key behavior**:
- Data filtered first (cached separately)
- Chart created from filtered data
- Chart also cached with composite key `chart_id:filter_state`
- Subsequent same-filter selections are instant (cache hit)
- Different filter selections show brief spinner but load quickly (data cache hit)

### Phase 4: Cache Strategy Summary

**Existing Chart Cache** (`src/utils/chart_loader.py`):
- No changes needed
- Continues to cache rendered charts
- Keys can be simple (Mode 1) or composite (Mode 2)

**New Data Cache** (`src/utils/data_cache.py`):
- Caches filtered DataFrames
- Prevents redundant filtering operations
- Speeds up Mode 2 chart generation

**Cache Invalidation**:
- Both caches persist until kernel restart
- Manual clear available: `clear_chart_cache()` and `clear_data_cache()`
- No automatic invalidation (matches existing pattern)

### Phase 5: Example Implementation

**File**: `dashboards/example_dashboard.ipynb` (MODIFY)

Update analytics page to demonstrate both filter modes:

```python
def analytics_page():
    """Analytics page with filterable charts."""

    # Example 1: Category/Series Filtering (Mode 1 - Client-Side)
    # Prepare multi-series data
    revenue_by_product = {
        'Product A': df['Revenue'] * 0.4,
        'Product B': df['Revenue'] * 0.35,
        'Product C': df['Revenue'] * 0.25
    }

    category_filtered_chart = create_filterable_category_chart(
        v.Container(),
        'revenue_by_product',
        df['Date'],
        revenue_by_product,
        'Revenue by Product (Category Filter)'
    )

    # Example 2: Data Point Filtering (Mode 2 - Data Filter)
    # Assume df has 'Region' column
    def create_regional_chart(filtered_df):
        fig = bar_chart(
            filtered_df['Date'],
            filtered_df['Users'],
            'Users by Region',
            'Date',
            'Users'
        )
        return chart_card(fig)

    data_filtered_chart = create_filterable_data_chart(
        v.Container(),
        'users_by_region',
        df,  # Full DataFrame
        ['North', 'South', 'East', 'West'],  # Filter options
        create_regional_chart,
        filter_col='Region'
    )

    return v.Container(fluid=True, children=[
        v.Html(tag='h1', class_='mb-4', children=['Analytics with Filters']),
        v.Row(children=[
            v.Col(cols=12, children=[category_filtered_chart])
        ]),
        v.Row(children=[
            v.Col(cols=12, children=[data_filtered_chart])
        ])
    ])
```

### Phase 6: Sample Data Update

**File**: `src/data/sample_data.py` (MODIFY)

Add multi-category data generation:

```python
def generate_timeseries_data(periods=30, include_categories=True):
    """
    Generate sample time series data.

    Args:
        periods: Number of time periods
        include_categories: If True, add Region and Product columns

    Returns:
        DataFrame with Date, Revenue, Users, Conversion, and optional categories
    """
    dates = pd.date_range(end=pd.Timestamp.today(), periods=periods, freq='D')

    df = pd.DataFrame({
        'Date': dates,
        'Revenue': np.random.randint(1000, 5000, size=periods),
        'Users': np.random.randint(100, 500, size=periods),
        'Conversion': np.random.uniform(2.0, 8.0, size=periods)
    })

    if include_categories:
        # Add categorical columns for filtering
        regions = ['North', 'South', 'East', 'West']
        products = ['Product A', 'Product B', 'Product C']

        df['Region'] = np.random.choice(regions, size=periods)
        df['Product'] = np.random.choice(products, size=periods)

    return df
```

## Critical Files

### New Files
1. **`src/components/filters.py`** - Filter UI components (checkbox groups, value extraction)
2. **`src/utils/data_cache.py`** - Data-level caching for filtered datasets

### Modified Files
1. **`src/components/charts.py`** - Add `multi_series_chart()`, `create_filterable_category_chart()`, `create_filterable_data_chart()`
2. **`src/data/sample_data.py`** - Add categorical columns to sample data
3. **`dashboards/example_dashboard.ipynb`** - Update analytics page with filter examples

### Unchanged Files
- **`src/utils/chart_loader.py`** - No changes needed, works as-is
- **`src/components/loading.py`** - Reused for brief spinners in Mode 2

## Cache Behavior Matrix

| Filter Mode | First Load | Same Filter | Different Filter | Cache Keys |
|-------------|------------|-------------|------------------|------------|
| **Mode 1: Category** | Async load + cache | Instant (client-side) | Instant (client-side) | `'chart_id'` |
| **Mode 2: Data** | Async load + cache | Instant (cache hit) | Brief spinner + cache | `'chart_id:filterA_filterB'` |

## User Experience Flow

### Mode 1: Category Filtering
1. User navigates to Analytics → Shows spinner
2. Chart loads with all series → Cached
3. User unchecks "Product B" → **Instant** trace visibility toggle
4. User rechecks "Product B" → **Instant** trace visibility toggle
5. User navigates away and back → **Instant** load from cache

### Mode 2: Data Filtering
1. User navigates to Analytics → Shows spinner
2. Chart loads with all data → Cached
3. User unchecks "North" region → Brief "Updating..." spinner (200ms)
4. Filtered chart appears → Cached with new key
5. User checks "North" again → Brief spinner (100ms, data cache hit)
6. Original chart appears → Cached chart hit, instant

## Performance Characteristics

**Mode 1 Advantages**:
- Zero regeneration cost
- Instant updates
- Single cache entry
- Client-side only

**Mode 2 Advantages**:
- Lower memory (only visible data in chart)
- Flexible filtering (any condition)
- Data cache speeds up regeneration
- Chart cache prevents redundant renders

**Combined System**:
- Use Mode 1 for "show/hide series" use cases
- Use Mode 2 for "subset data" use cases
- Both work with existing cache infrastructure
- No conflicts between modes

## Verification Plan

### Manual Testing

1. **Test Mode 1 (Category Filtering)**
   ```bash
   uv run voila dashboards/example_dashboard.ipynb
   ```
   - Navigate to Analytics
   - Verify revenue by product chart loads
   - Toggle product checkboxes
   - Confirm instant updates (no spinner)
   - Verify legend shows/hides traces
   - Navigate away and back
   - Confirm instant reload from cache

2. **Test Mode 2 (Data Filtering)**
   - On same Analytics page
   - Verify users by region chart loads
   - Toggle region checkboxes
   - Confirm brief spinner appears
   - Verify chart updates with filtered data
   - Toggle back to original selection
   - Confirm faster load (cache hit)

3. **Test Cache Management**
   ```python
   from src.utils.chart_loader import get_cached_chart_ids
   from src.utils.data_cache import clear_data_cache

   # Check what's cached
   print(get_cached_chart_ids())
   # Should show multiple keys for Mode 2 charts

   # Clear and verify refresh works
   clear_data_cache()
   ```

### Integration Testing

1. Verify checkboxes maintain state during filter operations
2. Test with all checkboxes unchecked (edge case)
3. Test with single checkbox (minimum case)
4. Test rapid checkbox toggling (no race conditions)
5. Verify FigureWidget updates don't break interactivity (hover, zoom)

### Performance Testing

1. Load chart with 15 categories (upper bound)
2. Measure Mode 1 filter update time (should be < 50ms)
3. Measure Mode 2 filter update time (should be < 500ms)
4. Verify memory usage doesn't balloon with multiple filter states cached

## Future Enhancements

Potential additions (not in this plan):

1. **Select/Deselect All** buttons for filter groups
2. **Search/Filter** the filter options themselves
3. **Persistent filter state** across page navigation
4. **URL parameters** to share filtered views
5. **Date range pickers** for temporal filtering
6. **Slider filters** for numeric range filtering

## Technical Notes

### FigureWidget Trace Visibility

Plotly's `trace.visible` property accepts:
- `True` - Trace is visible
- `False` - Trace is hidden
- `'legendonly'` - Hidden but shows in legend (clickable)

For checkbox filtering, we use `True`/`False` for simplicity.

### Cache Key Stability

Mode 2 cache keys use sorted filter lists to ensure:
```python
['A', 'B', 'C'] → 'chart_id:A_B_C'
['C', 'A', 'B'] → 'chart_id:A_B_C'  # Same key
```

This prevents cache duplication from selection order differences.

### Event Handler Closure

Filter handlers use closure to capture the specific `figure_widget` reference:
```python
def on_filter_change(widget, event, data):
    # Captures figure_widget from outer scope
    for trace in figure_widget.data:
        trace.visible = trace.name in selected
```

This ensures each chart's filters only affect that chart.

## Implementation Priority

1. ✅ Phase 1: Filter components (`filters.py`)
2. ✅ Phase 2: Mode 1 client-side filtering (`charts.py` modifications)
3. ✅ Phase 3: Mode 2 data filtering (`data_cache.py` + `charts.py`)
4. ✅ Phase 4: Sample data with categories (`sample_data.py`)
5. ✅ Phase 5: Example dashboard integration (`example_dashboard.ipynb`)
6. ✅ Phase 6: Testing and verification

Total estimated implementation time: 3-4 hours
