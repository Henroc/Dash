# Quick Start Guide

## Run the Example Dashboard

```bash
# Make sure you're in the project directory
cd /home/corne/dev/dash

# Activate virtual environment
source .venv/bin/activate

# Run the example dashboard
voila dashboards/example_dashboard.ipynb \
  --VoilaConfiguration.file_whitelist="['.*']" \
  --VoilaConfiguration.enable_nbextensions=True
```

Visit http://localhost:8866/

## Create Your Own Dashboard

### Step 1: Create a New Notebook

Create `dashboards/my_dashboard.ipynb`

### Step 2: Use the Component Library

```python
from src.app import DashboardApp
from src.components.cards import metric_card
from src.components.charts import line_chart, chart_card
from src.data.sample_data import generate_timeseries_data
import ipyvuetify as v

# Load data
df = generate_timeseries_data()

# Define pages
def my_page():
    card = metric_card('Sales', '$50,000', 'mdi-cash', 'success')
    return v.Container(fluid=True, children=[
        v.Row(children=[v.Col(cols=3, children=[card])])
    ])

# Create app
app = DashboardApp(title='My Dashboard')
app.add_page('home', my_page, icon='mdi-home', text='Home')
app.render()
```

### Step 3: Run Your Dashboard

```bash
voila dashboards/my_dashboard.ipynb \
  --VoilaConfiguration.file_whitelist="['.*']" \
  --VoilaConfiguration.enable_nbextensions=True
```

## Key Benefits

### Before (monolithic notebook):
- 350+ lines in one notebook
- Hard to reuse code
- Difficult to maintain
- Copy/paste to create new dashboards

### After (component-based):
- ~50 lines per dashboard notebook
- Reusable components
- Easy to maintain
- Consistent look and feel
- Fast dashboard creation

## Available Components

See `README.md` for full component documentation.

### Most Common Components:

**Cards:**
- `metric_card()` - Metric with icon
- `activity_card()` - Activity feed
- `stats_card()` - Statistics summary

**Charts:**
- `line_chart()` - Line chart
- `bar_chart()` - Bar chart
- `chart_card()` - Wrap chart in card

**Tables:**
- `data_table_card()` - DataFrame to table card

**Data:**
- `generate_timeseries_data()` - Sample timeseries
- `generate_metrics()` - Sample metrics
- `generate_activity_feed()` - Sample activities

## Project Structure

```
src/
  components/  - Reusable UI components
  data/        - Data utilities
  utils/       - Helper functions
  app.py       - Dashboard builder

dashboards/    - Your dashboard notebooks
```

## Tips

1. **Start with example_dashboard.ipynb** - Copy and modify it
2. **Use sample data** - Great for prototyping
3. **Create reusable page functions** - Keep pages modular
4. **Add new components** - Extend `src/components/` as needed
