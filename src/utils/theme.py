"""Theme and styling utilities for dashboards."""

import ipyvuetify as v


def get_custom_css():
    """
    Get custom CSS for dashboard layout.

    Returns:
        v.Html: HTML style element with custom CSS
    """
    return v.Html(
        tag='style',
        children=['''
            body { margin: 0; padding: 0; overflow-x: hidden; }
            .v-application { overflow-x: hidden; }
            .dashboard-header {
                position: fixed !important;
                top: 0 !important;
                left: 0 !important;
                right: 0 !important;
                z-index: 100 !important;
            }
            .dashboard-drawer {
                position: fixed !important;
                top: 64px !important;
                left: 0 !important;
                width: 256px !important;
                height: calc(100vh - 64px) !important;
                z-index: 50 !important;
                overflow-y: auto !important;
                background-color: white !important;
            }
            .dashboard-content {
                margin-left: 256px !important;
                margin-top: 64px !important;
                padding: 24px !important;
                min-height: calc(100vh - 128px) !important;
                max-width: calc(100vw - 256px) !important;
                overflow-x: hidden !important;
                box-sizing: border-box !important;
            }
            .dashboard-content .container { max-width: 100% !important; }
            .dashboard-footer {
                margin-left: 256px !important;
                max-width: calc(100vw - 256px) !important;
                box-sizing: border-box !important;
            }
        ''']
    )


# Color palette
COLORS = {
    'primary': '#1976D2',
    'secondary': '#424242',
    'success': '#4CAF50',
    'warning': '#FB8C00',
    'error': '#FF5252',
    'info': '#2196F3',
}


# Material Design Icons commonly used
ICONS = {
    'dashboard': 'mdi-view-dashboard',
    'analytics': 'mdi-chart-bar',
    'data': 'mdi-table',
    'settings': 'mdi-cog',
    'users': 'mdi-account-group',
    'notifications': 'mdi-bell',
    'user_account': 'mdi-account-circle',
    'revenue': 'mdi-cash',
    'chart': 'mdi-chart-line',
    'check': 'mdi-check-circle',
    'alert': 'mdi-alert-circle',
}
