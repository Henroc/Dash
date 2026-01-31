"""Reusable table components."""

import ipyvuetify as v
import pandas as pd
from typing import List, Dict


def data_table_card(
    df: pd.DataFrame,
    title: str = 'Data Table',
    columns: List[str] = None,
    max_rows: int = None,
    elevation: int = 2
) -> v.Card:
    """
    Create a data table card from a pandas DataFrame.

    Args:
        df: pandas DataFrame
        title: Card title
        columns: List of column names to display (None = all)
        max_rows: Maximum rows to display (None = all)
        elevation: Card elevation

    Returns:
        v.Card: Card containing the data table
    """
    if columns:
        df = df[columns]

    if max_rows:
        df = df.head(max_rows)

    # Create headers
    headers = [
        {'text': col, 'value': col.lower().replace(' ', '_')}
        for col in df.columns
    ]

    # Create items
    items = []
    for _, row in df.iterrows():
        item = {
            col.lower().replace(' ', '_'): str(row[col])
            for col in df.columns
        }
        items.append(item)

    data_table = v.DataTable(
        headers=headers,
        items=items,
        class_='elevation-1'
    )

    return v.Card(
        class_='ma-2 pa-4',
        elevation=elevation,
        children=[
            v.CardTitle(children=[title]),
            v.CardText(children=[data_table])
        ]
    )


def simple_table(
    data: List[Dict[str, str]],
    headers: List[Dict[str, str]] = None
) -> v.DataTable:
    """
    Create a simple data table.

    Args:
        data: List of dictionaries representing rows
        headers: List of header dictionaries with 'text' and 'value' keys

    Returns:
        v.DataTable: Configured data table

    Example:
        data = [
            {'name': 'John', 'age': '30'},
            {'name': 'Jane', 'age': '25'}
        ]
        headers = [
            {'text': 'Name', 'value': 'name'},
            {'text': 'Age', 'value': 'age'}
        ]
    """
    if headers is None and data:
        # Auto-generate headers from first item
        headers = [
            {'text': key.replace('_', ' ').title(), 'value': key}
            for key in data[0].keys()
        ]

    return v.DataTable(
        headers=headers,
        items=data,
        class_='elevation-1'
    )
