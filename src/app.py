"""Main dashboard app builder."""

import ipyvuetify as v
from IPython.display import display
from typing import Dict, Callable, List

from src.utils.theme import get_custom_css
from src.components.layout import (
    create_header,
    create_drawer,
    create_footer,
    create_main_content
)


class DashboardApp:
    """
    Dashboard application builder.

    Provides a simple API for creating multi-page dashboards with
    consistent layout and navigation.

    Example:
        app = DashboardApp(title='My Dashboard')
        app.add_page('home', home_page_component, icon='mdi-view-dashboard', text='Home')
        app.add_page('analytics', analytics_page, icon='mdi-chart-bar', text='Analytics')
        app.render()
    """

    def __init__(
        self,
        title: str = "Dashboard",
        show_notifications: bool = True,
        show_user_menu: bool = True,
        copyright_text: str = "© 2026 Dashboard. Built with Voila + Vuetify",
        footer_links: List[Dict[str, str]] = None
    ):
        """
        Initialize the dashboard app.

        Args:
            title: Dashboard title shown in header
            show_notifications: Show notification bell in header
            show_user_menu: Show user menu in header
            copyright_text: Footer copyright text
            footer_links: Footer links
        """
        self.title = title
        self.show_notifications = show_notifications
        self.show_user_menu = show_user_menu
        self.copyright_text = copyright_text
        self.footer_links = footer_links or [
            {'text': 'Privacy'},
            {'text': 'Terms'},
            {'text': 'Help'}
        ]

        self.pages: Dict[str, Callable] = {}
        self.nav_items: List[Dict[str, str]] = []
        self.content_container = v.Container(fluid=True, class_='pa-4', children=[])
        self.current_page = None

    def add_page(
        self,
        page_id: str,
        page_component: Callable,
        icon: str,
        text: str
    ):
        """
        Add a page to the dashboard.

        Args:
            page_id: Unique page identifier
            page_component: Function that returns page content
            icon: Material Design Icon (e.g., 'mdi-view-dashboard')
            text: Navigation menu text
        """
        self.pages[page_id] = page_component
        self.nav_items.append({
            'icon': icon,
            'text': text,
            'page': page_id
        })

    def switch_page(self, page_id: str):
        """
        Switch to a different page.

        Args:
            page_id: Page identifier to switch to
        """
        if page_id in self.pages:
            self.current_page = page_id
            page_content = self.pages[page_id]()
            self.content_container.children = [page_content]

    def render(self):
        """Render the complete dashboard."""
        # Load first page by default
        if self.pages and not self.current_page:
            first_page = list(self.pages.keys())[0]
            self.switch_page(first_page)

        # Create layout components
        custom_css = get_custom_css()
        header = create_header(
            title=self.title,
            show_notifications=self.show_notifications,
            show_user_menu=self.show_user_menu
        )
        drawer = create_drawer(
            nav_items=self.nav_items,
            on_navigate=self.switch_page
        )
        main_content = create_main_content(self.content_container)
        footer = create_footer(
            copyright_text=self.copyright_text,
            links=self.footer_links
        )

        # Assemble complete layout
        layout = v.Container(
            fluid=True,
            class_='pa-0 ma-0',
            style_='max-width: 100%; overflow-x: hidden;',
            children=[
                custom_css,
                header,
                drawer,
                main_content,
                footer
            ]
        )

        display(layout)
