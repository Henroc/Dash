"""Reusable layout components: Header, Drawer, Footer."""

import ipyvuetify as v
from typing import List, Dict, Callable


def create_header(
    title: str = "Dashboard",
    show_notifications: bool = True,
    show_user_menu: bool = True,
    color: str = 'primary',
    dark: bool = True
) -> v.AppBar:
    """
    Create a standard dashboard header.

    Args:
        title: Header title text
        show_notifications: Show notification bell icon
        show_user_menu: Show user account icon
        color: Header color (default: 'primary')
        dark: Use dark theme for header

    Returns:
        v.AppBar: Configured header component
    """
    children = [v.ToolbarTitle(children=[title]), v.Spacer()]

    if show_notifications:
        children.append(v.Btn(icon=True, children=[v.Icon(children=['mdi-bell'])]))

    if show_user_menu:
        children.append(v.Btn(icon=True, children=[v.Icon(children=['mdi-account-circle'])]))

    return v.AppBar(
        color=color,
        dark=dark,
        class_='dashboard-header',
        children=children
    )


def create_drawer(
    nav_items: List[Dict[str, str]],
    on_navigate: Callable[[str], None],
    width: int = 256
) -> v.Card:
    """
    Create a navigation drawer with menu items.

    Args:
        nav_items: List of navigation items with 'icon', 'text', and 'page' keys
        on_navigate: Callback function when navigation item is clicked
        width: Drawer width in pixels

    Returns:
        v.Card: Configured drawer component

    Example:
        nav_items = [
            {'icon': 'mdi-view-dashboard', 'text': 'Dashboard', 'page': 'home'},
            {'icon': 'mdi-chart-bar', 'text': 'Analytics', 'page': 'analytics'}
        ]
    """
    nav_list_items = []

    for item in nav_items:
        # Use default argument to capture the current value of page
        def create_click_handler(page_id=item['page']):
            def handler(widget, event, data):
                on_navigate(page_id)
            return handler

        list_item = v.ListItem(
            button=True,  # Make it clickable
            children=[
                v.ListItemIcon(children=[v.Icon(children=[item['icon']])]),
                v.ListItemContent(children=[v.ListItemTitle(children=[item['text']])])
            ]
        )
        list_item.on_event('click', create_click_handler())
        nav_list_items.append(list_item)

    return v.Card(
        class_='dashboard-drawer elevation-4',
        children=[
            v.List(
                dense=True,
                children=nav_list_items
            )
        ]
    )


def create_footer(
    copyright_text: str = "© 2026 Dashboard",
    links: List[Dict[str, str]] = None
) -> v.Footer:
    """
    Create a standard dashboard footer.

    Args:
        copyright_text: Copyright text to display
        links: List of footer links with 'text' and optional 'url' keys

    Returns:
        v.Footer: Configured footer component
    """
    if links is None:
        links = [
            {'text': 'Privacy'},
            {'text': 'Terms'},
            {'text': 'Help'}
        ]

    link_buttons = [
        v.Btn(text=True, small=True, children=[link['text']])
        for link in links
    ]

    return v.Footer(
        color='grey lighten-3',
        class_='dashboard-footer',
        children=[
            v.Container(
                fluid=True,
                children=[
                    v.Row(
                        children=[
                            v.Col(children=[copyright_text]),
                            v.Col(class_='text-right', children=link_buttons)
                        ]
                    )
                ]
            )
        ]
    )


def create_main_content(content_container) -> v.Container:
    """
    Create the main content area wrapper.

    Args:
        content_container: Container with page content

    Returns:
        v.Container: Wrapped content area
    """
    return v.Container(
        fluid=True,
        class_='dashboard-content',
        children=[content_container]
    )
