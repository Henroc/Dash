"""Reusable chart components using Plotly with HTML rendering."""

import ipyvuetify as v
import plotly.graph_objects as go
from typing import List, Optional, Callable, Dict
from src.components.filters import filter_checkbox_group, get_selected_values
from src.components.loading import loading_spinner
from src.utils.chart_loader import load_chart_async


def chart_card(
    figure: go.Figure,
    title: str = None,
    elevation: int = 2
) -> v.Card:
    """
    Wrap a Plotly figure in a card using FigureWidget.

    Args:
        figure: Plotly Figure object
        title: Optional card title
        elevation: Card elevation

    Returns:
        v.Card: Card containing the interactive chart
    """
    children = []
    if title:
        children.append(v.CardTitle(children=[title]))

    # Convert to FigureWidget for proper rendering in Voila
    figure_widget = go.FigureWidget(figure)

    children.append(v.CardText(children=[figure_widget]))

    return v.Card(
        class_='ma-2 pa-4',
        elevation=elevation,
        children=children
    )


def line_chart(
    x_data: list,
    y_data: list,
    title: str = 'Line Chart',
    x_label: str = 'X',
    y_label: str = 'Y',
    color: str = '#1976D2',
    height: int = 400,
    width: int = None
) -> go.Figure:
    """
    Create an interactive line chart.

    Args:
        x_data: X-axis data
        y_data: Y-axis data
        title: Chart title
        x_label: X-axis label
        y_label: Y-axis label
        color: Line color
        height: Chart height in pixels
        width: Chart width in pixels (None = auto)

    Returns:
        go.Figure: Plotly Figure object
    """
    fig = go.Figure()

    # Add scatter trace
    fig.add_trace(go.Scatter(
        x=list(x_data),
        y=list(y_data),
        mode='lines+markers',
        line=dict(color=color, width=2),
        marker=dict(size=6, color=color),
        name=y_label,
        showlegend=False
    ))

    # Update layout
    fig.update_layout(
        title=dict(text=title, x=0.5, xanchor='center'),
        xaxis_title=x_label,
        yaxis_title=y_label,
        height=height,
        width=width,
        hovermode='closest',
        template='plotly_white',
        margin=dict(l=60, r=40, t=60, b=60),
        plot_bgcolor='white',
        paper_bgcolor='white'
    )

    # Update axes
    fig.update_xaxes(showgrid=True, gridcolor='lightgray')
    fig.update_yaxes(showgrid=True, gridcolor='lightgray')

    return fig


def bar_chart(
    x_data: list,
    y_data: list,
    title: str = 'Bar Chart',
    x_label: str = 'X',
    y_label: str = 'Y',
    color: str = '#4CAF50',
    height: int = 400,
    width: int = None
) -> go.Figure:
    """
    Create an interactive bar chart.

    Args:
        x_data: X-axis data (categories)
        y_data: Y-axis data (values)
        title: Chart title
        x_label: X-axis label
        y_label: Y-axis label
        color: Bar color
        height: Chart height in pixels
        width: Chart width in pixels (None = auto)

    Returns:
        go.Figure: Plotly Figure object
    """
    fig = go.Figure()

    # Add bar trace
    fig.add_trace(go.Bar(
        x=list(x_data),
        y=list(y_data),
        marker_color=color,
        name=y_label,
        showlegend=False
    ))

    # Update layout
    fig.update_layout(
        title=dict(text=title, x=0.5, xanchor='center'),
        xaxis_title=x_label,
        yaxis_title=y_label,
        height=height,
        width=width,
        hovermode='closest',
        template='plotly_white',
        margin=dict(l=60, r=40, t=60, b=60),
        plot_bgcolor='white',
        paper_bgcolor='white'
    )

    # Update axes
    fig.update_xaxes(showgrid=True, gridcolor='lightgray')
    fig.update_yaxes(showgrid=True, gridcolor='lightgray')

    return fig


def pie_chart(
    labels: list,
    values: list,
    title: str = 'Pie Chart',
    colors: Optional[List[str]] = None,
    height: int = 400,
    width: int = None
) -> go.Figure:
    """
    Create an interactive pie chart.

    Args:
        labels: Category labels
        values: Category values
        title: Chart title
        colors: Custom colors for each slice
        height: Chart height in pixels
        width: Chart width in pixels (None = auto)

    Returns:
        go.Figure: Plotly Figure object
    """
    fig = go.Figure()

    fig.add_trace(go.Pie(
        labels=list(labels),
        values=list(values),
        marker=dict(colors=colors) if colors else None,
        textinfo='label+percent',
        hoverinfo='label+value+percent'
    ))

    fig.update_layout(
        title=dict(text=title, x=0.5, xanchor='center'),
        height=height,
        width=width,
        template='plotly_white',
        margin=dict(l=50, r=50, t=80, b=50)
    )

    return fig


def area_chart(
    x_data: list,
    y_data: list,
    title: str = 'Area Chart',
    x_label: str = 'X',
    y_label: str = 'Y',
    color: str = '#2196F3',
    height: int = 400,
    width: int = None
) -> go.Figure:
    """
    Create an interactive area chart.

    Args:
        x_data: X-axis data
        y_data: Y-axis data
        title: Chart title
        x_label: X-axis label
        y_label: Y-axis label
        color: Fill color
        height: Chart height in pixels
        width: Chart width in pixels (None = auto)

    Returns:
        go.Figure: Plotly Figure object
    """
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=list(x_data),
        y=list(y_data),
        mode='lines',
        fill='tozeroy',
        line=dict(color=color, width=2),
        fillcolor=color,
        name=y_label,
        showlegend=False
    ))

    fig.update_layout(
        title=dict(text=title, x=0.5, xanchor='center'),
        xaxis_title=x_label,
        yaxis_title=y_label,
        height=height,
        width=width,
        hovermode='closest',
        template='plotly_white',
        margin=dict(l=60, r=40, t=60, b=60)
    )

    fig.update_xaxes(showgrid=True, gridcolor='lightgray')
    fig.update_yaxes(showgrid=True, gridcolor='lightgray')

    return fig


def multi_line_chart(
    x_data: list,
    y_data_dict: dict,
    title: str = 'Multi-Line Chart',
    x_label: str = 'X',
    y_label: str = 'Y',
    height: int = 400,
    width: int = None
) -> go.Figure:
    """
    Create a multi-line chart with multiple series.

    Args:
        x_data: X-axis data (shared across all lines)
        y_data_dict: Dictionary with {series_name: y_values}
        title: Chart title
        x_label: X-axis label
        y_label: Y-axis label
        height: Chart height in pixels
        width: Chart width in pixels (None = auto)

    Returns:
        go.Figure: Plotly Figure object

    Example:
        y_data = {
            'Revenue': [100, 150, 200],
            'Costs': [80, 90, 110]
        }
        fig = multi_line_chart([1, 2, 3], y_data)
    """
    fig = go.Figure()

    for name, y_data in y_data_dict.items():
        fig.add_trace(go.Scatter(
            x=list(x_data),
            y=list(y_data),
            mode='lines+markers',
            name=name,
            line=dict(width=2),
            marker=dict(size=6)
        ))

    fig.update_layout(
        title=dict(text=title, x=0.5, xanchor='center'),
        xaxis_title=x_label,
        yaxis_title=y_label,
        height=height,
        width=width,
        hovermode='closest',
        template='plotly_white',
        margin=dict(l=60, r=40, t=60, b=60),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )

    fig.update_xaxes(showgrid=True, gridcolor='lightgray')
    fig.update_yaxes(showgrid=True, gridcolor='lightgray')

    return fig


def multi_series_chart(
    x_data: list,
    y_data_dict: Dict[str, list],
    title: str = 'Multi-Series Chart',
    x_label: str = 'X',
    y_label: str = 'Y',
    chart_type: str = 'line',
    height: int = 400,
    width: int = None
) -> go.Figure:
    """
    Create chart with multiple series as separate traces.
    Each series can be toggled via trace.visible property.

    Args:
        x_data: Shared x-axis data
        y_data_dict: Dict of {series_name: y_data_list}
        title: Chart title
        x_label: X-axis label
        y_label: Y-axis label
        chart_type: 'line', 'bar', or 'scatter'
        height: Chart height in pixels
        width: Chart width in pixels (None = auto)

    Returns:
        go.Figure: Plotly Figure with separate trace per series
    """
    fig = go.Figure()

    # Add each series as a separate trace
    for series_name, y_data in y_data_dict.items():
        if chart_type == 'line':
            trace = go.Scatter(
                x=list(x_data),
                y=list(y_data),
                mode='lines+markers',
                name=series_name,
                visible=True,  # Initially visible
                line=dict(width=2),
                marker=dict(size=6)
            )
        elif chart_type == 'bar':
            trace = go.Bar(
                x=list(x_data),
                y=list(y_data),
                name=series_name,
                visible=True
            )
        elif chart_type == 'scatter':
            trace = go.Scatter(
                x=list(x_data),
                y=list(y_data),
                mode='markers',
                name=series_name,
                visible=True,
                marker=dict(size=8)
            )
        else:
            raise ValueError(f"Unsupported chart_type: {chart_type}")

        fig.add_trace(trace)

    # Layout configuration
    fig.update_layout(
        title=dict(text=title, x=0.5, xanchor='center'),
        xaxis_title=x_label,
        yaxis_title=y_label,
        height=height,
        width=width,
        showlegend=True,
        hovermode='x unified',
        template='plotly_white',
        margin=dict(l=60, r=40, t=60, b=60),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )

    fig.update_xaxes(showgrid=True, gridcolor='lightgray')
    fig.update_yaxes(showgrid=True, gridcolor='lightgray')

    return fig


def create_filterable_category_chart(
    container: v.Container,
    chart_id: str,
    x_data: list,
    y_data_dict: Dict[str, list],
    title: str,
    x_label: str = 'X',
    y_label: str = 'Y',
    chart_type: str = 'line',
    filter_label: str = 'Select Categories'
) -> v.Row:
    """
    Create chart with category filtering using client-side trace manipulation.
    Mode 1: Instant updates by toggling trace visibility.

    Args:
        container: Container to place the chart (not used, for API consistency)
        chart_id: Unique chart ID for caching
        x_data: Shared x-axis data
        y_data_dict: Dict of {series_name: y_data_list}
        title: Chart title
        x_label: X-axis label
        y_label: Y-axis label
        chart_type: 'line', 'bar', or 'scatter'
        filter_label: Label for filter panel

    Returns:
        v.Row: Layout with filter panel and chart
    """
    # Create filter panel
    categories = list(y_data_dict.keys())
    filter_panel, checkboxes, category_list = filter_checkbox_group(
        categories,
        None,  # Will set handler after chart creation
        label=filter_label
    )

    # Create chart container
    chart_container = v.Container(children=[loading_spinner('Loading chart...')])

    # Load chart async (cache this)
    def create_chart():
        fig = multi_series_chart(
            x_data, y_data_dict, title, x_label, y_label, chart_type
        )
        figure_widget = go.FigureWidget(fig)

        # Connect filter handler to manipulate this specific figure_widget
        def on_filter_change(widget, event, data):
            selected = get_selected_values(checkboxes, category_list)
            # Update trace visibility
            with figure_widget.batch_update():
                for trace in figure_widget.data:
                    trace.visible = trace.name in selected

        # Attach handler to each checkbox
        for cb in checkboxes:
            cb.on_event('change', on_filter_change)

        # Manually create card to preserve figure_widget reference
        # Don't use chart_card() as it creates a new FigureWidget instance
        children = []
        if title:
            children.append(v.CardTitle(children=[title]))
        children.append(v.CardText(children=[figure_widget]))

        return v.Card(
            class_='ma-2 pa-4',
            elevation=2,
            children=children
        )

    load_chart_async(chart_container, chart_id, create_chart)

    # Return layout with filter + chart
    return v.Row(children=[
        v.Col(cols=12, md=3, children=[filter_panel]),
        v.Col(cols=12, md=9, children=[chart_container])
    ])


def create_filterable_data_chart(
    container: v.Container,
    chart_id: str,
    df,
    filter_options: List[str],
    chart_fn: Callable,
    filter_col: str = 'category',
    filter_label: str = 'Filter Data'
) -> v.Row:
    """
    Create chart with data point filtering.
    Mode 2: Smart cache bypass with data-level caching.

    Args:
        container: Container to place the chart (not used, for API consistency)
        chart_id: Base chart ID for caching
        df: Source DataFrame
        filter_options: List of filter values (e.g., ['Product A', 'Product B'])
        chart_fn: Function that takes filtered_df and returns v.Card with chart
        filter_col: Column name to filter on
        filter_label: Label for filter panel

    Returns:
        v.Row: Layout with filter panel and chart
    """
    from src.utils.data_cache import filter_and_cache_data

    # Create chart container
    chart_container = v.Container(children=[loading_spinner('Loading chart...')])

    # Create filter panel
    filter_panel, checkboxes, category_list = filter_checkbox_group(
        filter_options,
        None,  # Set handler below
        label=filter_label
    )

    # Filter change handler
    def on_filter_change(widget, event, data):
        selected = get_selected_values(checkboxes, category_list)

        # If nothing selected, use empty DataFrame
        if not selected:
            selected = []

        # Filter data (with caching)
        def filter_fn(source_df, categories):
            if not categories:
                return source_df.iloc[0:0]  # Empty DataFrame
            return source_df[source_df[filter_col].isin(categories)]

        filtered_df = filter_and_cache_data(
            f'{chart_id}_data',
            df,
            filter_fn,
            tuple(sorted(selected))  # Hashable and order-independent
        )

        # Create chart with filtered data
        # Use modified cache key to cache different filter states
        filter_state_key = f"{chart_id}:{'_'.join(sorted(selected)) if selected else 'empty'}"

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
