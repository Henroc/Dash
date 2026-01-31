# Voila Dashboard Project

A modular, reusable dashboard framework built with Voila and Vuetify.

## Features

- ✅ Modular component library
- ✅ Reusable UI components (cards, charts, tables)
- ✅ Simple API for creating new dashboards
- ✅ Material Design styling
- ✅ Fixed header and navigation drawer
- ✅ Responsive layout

## Project Structure

```
dash/
├── src/                    # Reusable Python modules
│   ├── components/        # UI components
│   ├── pages/            # Page templates
│   ├── data/             # Data utilities
│   ├── utils/            # Helper functions
│   └── app.py            # Dashboard app builder
├── dashboards/           # Individual dashboard notebooks
├── data/                 # Data files
├── assets/              # Static assets
└── config/              # Configuration files
```

## Quick Start

### 1. Installation

```bash
# Using uv (recommended)
uv pip install -e .

# Register Jupyter kernel
python -m ipykernel install --user --name=python3 --display-name="dash"
```

### 2. Create a New Dashboard

Create a new notebook in `dashboards/`:

```python
# Cell 1: Imports
from src.app import DashboardApp
from src.components.cards import metric_card, activity_card
from src.components.charts import line_chart, chart_card
from src.data.sample_data import generate_timeseries_data, generate_metrics
import ipyvuetify as v

# Cell 2: Load Data
df = generate_timeseries_data()
metrics = generate_metrics()

# Cell 3: Define Pages
def home_page():
    # Create metric cards
    cards = [
        v.Col(cols=12, sm=6, md=3, children=[
            metric_card('Total Revenue', metrics['total_revenue'], 'mdi-cash', 'success')
        ]),
        v.Col(cols=12, sm=6, md=3, children=[
            metric_card('Active Users', metrics['active_users'], 'mdi-account-group', 'primary')
        ])
    ]

    return v.Container(fluid=True, children=[
        v.Html(tag='h1', class_='mb-4', children=['Dashboard Overview']),
        v.Row(children=cards)
    ])

def analytics_page():
    fig = line_chart(df['Date'], df['Revenue'], 'Revenue Trend', 'Date', 'Revenue')

    return v.Container(fluid=True, children=[
        v.Html(tag='h1', class_='mb-4', children=['Analytics']),
        v.Row(children=[
            v.Col(cols=12, children=[chart_card(fig)])
        ])
    ])

# Cell 4: Create and Render Dashboard
app = DashboardApp(title='My Dashboard')
app.add_page('home', home_page, icon='mdi-view-dashboard', text='Home')
app.add_page('analytics', analytics_page, icon='mdi-chart-bar', text='Analytics')
app.render()
```

### 3. Run Dashboard

```bash
# Activate virtual environment
source .venv/bin/activate

# Run Voila
voila dashboards/your_dashboard.ipynb --VoilaConfiguration.file_whitelist="['.*']" --VoilaConfiguration.enable_nbextensions=True
```

## Available Components

### Layout Components

```python
from src.components.layout import create_header, create_drawer, create_footer

header = create_header(title="My Dashboard")
drawer = create_drawer(nav_items=[...], on_navigate=callback)
footer = create_footer(copyright_text="© 2026 My Company")
```

### Card Components

```python
from src.components.cards import metric_card, info_card, activity_card, stats_card

# Metric card with icon
card = metric_card('Revenue', '$10,000', 'mdi-cash', 'success')

# Info card
card = info_card('Info', 'Some content here')

# Activity feed
card = activity_card(items=[...])

# Stats summary
card = stats_card({'Metric 1': 'Value 1', 'Metric 2': 'Value 2'})
```

### Chart Components

```python
from src.components.charts import line_chart, bar_chart, chart_card

# Line chart
fig = line_chart(x_data, y_data, 'Chart Title', 'X Label', 'Y Label')

# Bar chart
fig = bar_chart(x_data, y_data, 'Chart Title', 'X Label', 'Y Label')

# Wrap in card
card = chart_card(fig, 'Chart Title')
```

### Table Components

```python
from src.components.tables import data_table_card, simple_table

# From pandas DataFrame
card = data_table_card(df, title='Data Table', max_rows=10)

# Simple table
table = simple_table(data=[...], headers=[...])
```

### Data Utilities

```python
from src.data.sample_data import (
    generate_timeseries_data,
    generate_metrics,
    generate_activity_feed
)

df = generate_timeseries_data(periods=30)
metrics = generate_metrics()
activities = generate_activity_feed()
```

## Dashboard App Builder

The `DashboardApp` class provides a simple way to create multi-page dashboards:

```python
from src.app import DashboardApp

app = DashboardApp(
    title='My Dashboard',
    show_notifications=True,
    show_user_menu=True
)

# Add pages
app.add_page('page_id', page_function, icon='mdi-icon', text='Page Name')

# Render
app.render()
```

## Customization

### Theme Colors

Edit `src/utils/theme.py` to customize colors:

```python
COLORS = {
    'primary': '#1976D2',
    'secondary': '#424242',
    'success': '#4CAF50',
    # ...
}
```

### Layout CSS

Edit `src/utils/theme.py` `get_custom_css()` function to customize layout.

## Examples

See `dashboards/main_dashboard.ipynb` for a complete example.

## Development

```bash
# Run tests (when available)
pytest tests/

# Format code
black src/

# Lint
flake8 src/
```

## Contributing

1. Create new components in `src/components/`
2. Follow the existing component patterns
3. Document all functions with docstrings
4. Test components before committing

## License

MIT
