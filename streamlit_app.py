import streamlit as st
import pandas as pd
import math
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt

# Set the title and favicon that appear in the Browser's tab bar.
st.set_page_config(
    page_title='Birthday Plot',
    page_icon=':birthday:', # This is an emoji shortcode. Could be a URL too.
)

# -----------------------------------------------------------------------------
# Draw the actual page

# Set the title that appears at the top of the page.
'''
# :birthday: Birthday Plot

Browse GDP data from the [World Bank Open Data](https://data.worldbank.org/) website. As you'll
notice, the data only goes to 2022 right now, and datapoints for certain years are often missing.
But it's otherwise a great (and did I mention _free_?) source of data.
'''

# Add some spacing
''
''

N = st.number_input(label='Number of points', min_value=1, max_value=200, value=100)
day = st.number_input(label='Day', min_value=1, max_value=31, value='min')
month = st.number_input(label='Month', min_value=1, max_value=12, value='min')

if 11 <= day % 100 <= 13:
    suffix = 'th'
elif day % 10 == 1:
    suffix = 'st'
elif day % 10 == 2:
    suffix = 'nd'
elif day % 10 == 3:
    suffix = 'rd'
else:
    suffix = 'th'

months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']

n = np.arange(N)
theta = 2*np.pi*(n/day + n**2/month + n**3/(day + month))
# Cumulative complex sum
z = np.cumsum(np.exp(1j * theta))

# Include starting point
z = np.insert(z, 0, 0 + 0j)

x = z.real
y = z.imag

# Plot
st.header(
    f'{day}{suffix} {months[int(month)-1]}',
    divider='gray'
)

fig, ax = plt.subplots(figsize=(7, 7))

ax.plot(x, y, linewidth=1.5)

ax.scatter(x[0], y[0], color='green', s=35, label='Start')
ax.scatter(x[-1], y[-1], color='red', s=35, label='End')

ax.set_aspect('equal', adjustable='box')
ax.axis('off')
ax.legend()

st.pyplot(fig)

plt.close(fig)
