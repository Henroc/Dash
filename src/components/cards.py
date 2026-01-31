"""Reusable card components for dashboards."""

import ipyvuetify as v
from typing import List, Dict, Any


def metric_card(
    title: str,
    value: str,
    icon: str,
    color: str = 'primary',
    elevation: int = 2
) -> v.Card:
    """
    Create a metric card with title, value, and icon.

    Args:
        title: Card title
        value: Metric value to display
        icon: Material Design Icon name (e.g., 'mdi-cash')
        color: Icon color
        elevation: Card elevation (shadow depth)

    Returns:
        v.Card: Configured metric card
    """
    return v.Card(
        class_='ma-2 pa-4',
        elevation=elevation,
        children=[
            v.CardTitle(children=[
                v.Row(children=[
                    v.Col(cols=8, children=[title]),
                    v.Col(cols=4, children=[
                        v.Icon(color=color, children=[icon])
                    ])
                ])
            ]),
            v.CardText(children=[
                v.Html(tag='h2', children=[value])
            ])
        ]
    )


def info_card(
    title: str,
    content: Any,
    elevation: int = 2,
    class_: str = 'ma-2 pa-4'
) -> v.Card:
    """
    Create a general information card.

    Args:
        title: Card title
        content: Card content (can be widget or list of widgets)
        elevation: Card elevation
        class_: CSS classes for the card

    Returns:
        v.Card: Configured info card
    """
    content_list = content if isinstance(content, list) else [content]

    return v.Card(
        class_=class_,
        elevation=elevation,
        children=[
            v.CardTitle(children=[title]),
            v.CardText(children=content_list)
        ]
    )


def activity_card(
    items: List[Dict[str, str]],
    title: str = 'Recent Activity',
    elevation: int = 2
) -> v.Card:
    """
    Create an activity feed card.

    Args:
        items: List of activity items with 'icon', 'color', 'title', 'subtitle' keys
        title: Card title
        elevation: Card elevation

    Returns:
        v.Card: Configured activity card

    Example:
        items = [
            {
                'icon': 'mdi-check-circle',
                'color': 'success',
                'title': 'New user registered',
                'subtitle': '2 minutes ago'
            }
        ]
    """
    list_items = []
    for item in items:
        list_items.append(
            v.ListItem(children=[
                v.ListItemIcon(children=[
                    v.Icon(children=[item['icon']], color=item.get('color', 'primary'))
                ]),
                v.ListItemContent(children=[
                    v.ListItemTitle(children=[item['title']]),
                    v.ListItemSubtitle(children=[item.get('subtitle', '')])
                ])
            ])
        )

    return v.Card(
        class_='ma-2 pa-4',
        elevation=elevation,
        children=[
            v.CardTitle(children=[title]),
            v.CardText(children=[
                v.List(children=list_items)
            ])
        ]
    )


def stats_card(
    stats: Dict[str, str],
    title: str = 'Summary',
    elevation: int = 2
) -> v.Card:
    """
    Create a statistics summary card.

    Args:
        stats: Dictionary of stat labels and values
        title: Card title
        elevation: Card elevation

    Returns:
        v.Card: Configured stats card
    """
    stat_items = [
        v.Html(tag='p', children=[f"{label}: {value}"])
        for label, value in stats.items()
    ]

    return v.Card(
        class_='ma-2 pa-4',
        elevation=elevation,
        children=[
            v.CardTitle(children=[title]),
            v.CardText(children=stat_items)
        ]
    )
