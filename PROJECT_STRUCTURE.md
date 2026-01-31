# Dashboard Project Structure

## Proposed Folder Structure

```
dash/
├── pyproject.toml                 # Dependencies and project config
├── README.md                      # Project documentation
├── .gitignore                     # Git ignore rules
│
├── dashboards/                    # Individual dashboard notebooks
│   ├── main_dashboard.ipynb      # Main dashboard (current)
│   ├── analytics_dashboard.ipynb # Analytics-focused dashboard
│   └── reports_dashboard.ipynb   # Reports dashboard
│
├── src/                          # Reusable Python modules
│   ├── __init__.py
│   ├── components/               # Reusable UI components
│   │   ├── __init__.py
│   │   ├── layout.py            # Header, Drawer, Footer
│   │   ├── cards.py             # Metric cards, info cards
│   │   ├── charts.py            # Chart components
│   │   ├── tables.py            # Data table components
│   │   └── navigation.py        # Navigation utilities
│   │
│   ├── pages/                    # Page templates
│   │   ├── __init__.py
│   │   ├── base_page.py         # Base page class
│   │   ├── dashboard_page.py    # Dashboard page template
│   │   ├── analytics_page.py    # Analytics page template
│   │   └── data_page.py         # Data page template
│   │
│   ├── data/                     # Data loading and processing
│   │   ├── __init__.py
│   │   ├── loaders.py           # Data loading utilities
│   │   ├── processors.py        # Data processing functions
│   │   └── sample_data.py       # Sample data generators
│   │
│   ├── utils/                    # Utility functions
│   │   ├── __init__.py
│   │   ├── theme.py             # Theme and styling utilities
│   │   ├── config.py            # Configuration management
│   │   └── helpers.py           # Helper functions
│   │
│   └── app.py                    # Main app builder/factory
│
├── assets/                       # Static assets
│   ├── styles/                  # Custom CSS
│   │   ├── theme.css
│   │   └── custom.css
│   ├── images/                  # Images and logos
│   └── icons/                   # Custom icons
│
├── data/                        # Data files
│   ├── raw/                    # Raw data
│   ├── processed/              # Processed data
│   └── exports/                # Exported data
│
├── config/                      # Configuration files
│   ├── voila.json              # Voila configuration
│   ├── dashboards.yaml         # Dashboard definitions
│   └── theme.yaml              # Theme configuration
│
├── notebooks/                   # Development/exploration notebooks
│   └── experiments/            # Experimental notebooks
│
└── tests/                      # Tests
    ├── test_components.py
    └── test_data.py
```

## Component Architecture

### 1. Layout Components (`src/components/layout.py`)
Reusable header, drawer, and footer components:
```python
def create_header(title, show_notifications=True, show_user_menu=True):
    \"\"\"Create a standard header for all dashboards\"\"\"

def create_drawer(nav_items, width=256):
    \"\"\"Create a navigation drawer with items\"\"\"

def create_footer(copyright_text, links=[]):
    \"\"\"Create a standard footer\"\"\"
```

### 2. Card Components (`src/components/cards.py`)
Reusable card types:
```python
def metric_card(title, value, icon, color='primary'):
    \"\"\"Create a metric card with icon\"\"\"

def info_card(title, content, actions=[]):
    \"\"\"Create an info card with content and actions\"\"\"

def activity_card(items):
    \"\"\"Create an activity feed card\"\"\"
```

### 3. Chart Components (`src/components/charts.py`)
Reusable chart wrappers:
```python
def line_chart(data, title, x_label, y_label):
    \"\"\"Create a line chart with standard styling\"\"\"

def bar_chart(data, title, x_label, y_label):
    \"\"\"Create a bar chart with standard styling\"\"\"
```

### 4. App Builder (`src/app.py`)
Dashboard factory for creating new dashboards:
```python
class DashboardApp:
    def __init__(self, title, theme='light'):
        self.title = title
        self.theme = theme
        self.pages = {}

    def add_page(self, name, page_component, icon):
        \"\"\"Add a page to the dashboard\"\"\"

    def render(self):
        \"\"\"Render the complete dashboard\"\"\"
```

## Usage Example

### Creating a New Dashboard

**dashboards/sales_dashboard.ipynb:**
```python
# Cell 1: Imports
from src.app import DashboardApp
from src.pages import DashboardPage, AnalyticsPage
from src.data.loaders import load_sales_data

# Cell 2: Load Data
sales_data = load_sales_data('2024')

# Cell 3: Create Dashboard
app = DashboardApp(title='Sales Dashboard')

# Add pages
app.add_page('overview', DashboardPage(sales_data), icon='mdi-view-dashboard')
app.add_page('analytics', AnalyticsPage(sales_data), icon='mdi-chart-bar')

# Cell 4: Render
app.render()
```

## Benefits

1. **DRY (Don't Repeat Yourself)**: Reusable components across dashboards
2. **Maintainability**: Changes to components affect all dashboards
3. **Consistency**: Same look and feel across all dashboards
4. **Rapid Development**: Create new dashboards quickly
5. **Testable**: Components can be unit tested
6. **Scalable**: Easy to add new components and dashboards

## Next Steps

1. Refactor current dashboard into modular components
2. Create reusable component library
3. Set up configuration management
4. Create dashboard templates
5. Add data loading utilities
6. Document component API
