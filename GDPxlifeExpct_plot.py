import plotly.express as px
import plotly.io as pio
import pandas as pd

# Set the renderer
pio.renderers.default = "browser"

# Load the data

data = px.data.gapminder()

# Convert the data to JSON and save it
data_json = data.to_json(orient='records', indent=2)
with open('gapminder_data.json', 'w') as f:
    f.write(data_json)

# Create the animated scatter plot
fig = px.scatter(
    data,
    x="gdpPercap",
    y="lifeExp",
    animation_frame="year",
    animation_group="country",
    size="pop",
    color="continent",
    hover_name="country",
    log_x=True,
    size_max=60,
    range_x=[200, 600000],
    range_y=[20, 90],
    title="Animated Scatter Plot of GDP vs Life Expectancy",
)

fig.show()
# Save the figure as an HTML file
fig.write_html("animated_scatter_plot.html")
