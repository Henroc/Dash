"""Loading UI components for dashboard."""

import ipyvuetify as v


def loading_spinner(message='Loading...', size=64):
    """
    Create a centered loading spinner with message.

    Args:
        message: Text to display below the spinner
        size: Size of the spinner in pixels

    Returns:
        v.Card: Card containing centered spinner and message
    """
    return v.Card(children=[
        v.CardText(class_='text-center pa-8', children=[
            v.ProgressCircular(indeterminate=True, color='primary', size=size),
            v.Html(tag='p', class_='mt-4', children=[message])
        ])
    ])
