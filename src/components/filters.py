"""
Filter UI Components

Reusable filter components for interactive dashboards.
"""

import ipyvuetify as v
import pandas as pd


def filter_checkbox_group(categories, on_change_callback, label='Filter by Category'):
    """
    Create checkbox group for filtering using individual boolean v_models.

    Args:
        categories: List of category names
        on_change_callback: Function called with (widget, event, data) on change
        label: Filter group label

    Returns:
        Tuple of (v.Card with checkboxes, list of checkbox widgets, categories list)
    """
    checkboxes = []
    for category in categories:
        checkbox = v.Checkbox(
            label=str(category),
            v_model=True,  # Individual boolean - initially checked
            class_='ml-2'
        )
        if on_change_callback:
            checkbox.on_event('change', on_change_callback)
        checkboxes.append(checkbox)

    filter_card = v.Card(
        elevation=2,
        class_='pa-4',
        children=[
            v.CardTitle(children=[label]),
            v.CardText(children=checkboxes)
        ]
    )

    return filter_card, checkboxes, categories


def get_selected_values(checkboxes, categories=None):
    """
    Extract selected values from checkbox list.

    Args:
        checkboxes: List of v.Checkbox widgets
        categories: List of category names corresponding to checkboxes

    Returns:
        List of values from checked checkboxes
    """
    selected = []
    for i, checkbox in enumerate(checkboxes):
        if checkbox.v_model:  # If checked (boolean True)
            if categories and i < len(categories):
                selected.append(categories[i])
            else:
                # Fallback: use label as category name
                selected.append(checkbox.label)
    return selected


def filter_data_by_categories(df, category_col, selected_categories):
    """
    Filter DataFrame by selected categories.

    Args:
        df: Source DataFrame
        category_col: Column name to filter on
        selected_categories: List of category values to keep

    Returns:
        Filtered DataFrame
    """
    if not selected_categories:
        # Return empty DataFrame with same structure if nothing selected
        return df.iloc[0:0]

    return df[df[category_col].isin(selected_categories)]
