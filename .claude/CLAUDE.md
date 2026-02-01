## Development Workflow

- This repo uses uv as package manager
    - Add new dependencies with: uv add <dependency>
    - Run code with uv run <python script>

## Widget Guidelines

- **ALWAYS use ipyvuetify (v.*) for all UI components**
- **NEVER use ipywidgets widgets for interactive UI** (buttons, tabs, inputs, etc.)
- **Exception:** Utility functions like `link` from traitlets are acceptable
- Mixing ipywidgets UI components with ipyvuetify causes widget communication issues in Voila
- For tabs, use `v.Tabs` and `v.TabsItems`, not `widgets.Tab`
- For buttons, inputs, and all interactive UI, use ipyvuetify components exclusively

## Chart Rendering

- **Use `go.FigureWidget(figure)` for Plotly charts** instead of HTML conversion
- FigureWidget renders properly in Voila without needing widgets.HTML
- Wrap FigureWidget in ipyvuetify components (e.g., v.Card, v.CardText)