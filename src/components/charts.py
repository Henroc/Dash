"""Reusable chart components using Plotly with HTML rendering."""

import ipyvuetify as v
import plotly.graph_objects as go
import ipywidgets as widgets
from typing import Any, List, Optional
import json


def chart_card(
    figure: go.Figure,
    title: str = None,
    elevation: int = 2
) -> v.Card:
    """
    Wrap a Plotly figure in a card using HTML rendering.

    Args:
        figure: Plotly Figure object
        title: Optional card title
        elevation: Card elevation

    Returns:
        v.Card: Card containing the chart as HTML
    """
    children = []
    if title:
        children.append(v.CardTitle(children=[title]))

    # Convert figure to HTML
    html_content = figure.to_html(
        include_plotlyjs='cdn',
        div_id=f'plotly-{id(figure)}',
        config={'responsive': True}
    )

    # Wrap in HTML widget
    html_widget = widgets.HTML(value=html_content)

    children.append(v.CardText(children=[html_widget]))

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
