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

Creates a unique graph for each day of the year. Provide number of points (1-10,000), day, and month (as numbers) and click enter!
'''

# Add some spacing
''
''

N = st.number_input(label='Number of points', min_value=1, max_value=10000, value=10000)
day = st.number_input(label='Day', min_value=1, max_value=31, value=26)
month = st.number_input(label='Month', min_value=1, max_value=12, value=12)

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
