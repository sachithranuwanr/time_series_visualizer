import time_series_visualizer

# Run line plot
line_fig = time_series_visualizer.draw_line_plot()
line_fig.savefig('line_plot.png')

# Run bar plot
bar_fig = time_series_visualizer.draw_bar_plot()
bar_fig.savefig('bar_plot.png')

# Run box plots
box_fig = time_series_visualizer.draw_box_plot()
box_fig.savefig('box_plot.png')
