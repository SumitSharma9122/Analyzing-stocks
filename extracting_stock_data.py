"""
Extracting and Visualizing Stock Data

Description:
Extracting essential data from a dataset and displaying it is a necessary part of data science;
therefore individuals can make correct decisions based on the data.
In this assignment, you will extract some stock data, you will then display this data in a graph.

Table of Contents:
- Define a Function that Makes a Graph
- Question 1: Use yfinance to Extract Stock Data
- Question 2: Use Webscraping to Extract Tesla Revenue Data
- Question 3: Use yfinance to Extract Stock Data
- Question 4: Use Webscraping to Extract GME Revenue Data
- Question 5: Plot Tesla Stock Graph
- Question 6: Plot GameStop Stock Graph

Estimated Time Needed: 30 min
"""

# --- Install required packages (uncomment if running locally with anaconda) ---
# !pip install yfinance
# !pip install bs4
# !pip install nbformat
# !pip install matplotlib

import yfinance as yf
import pandas as pd
import requests
from bs4 import BeautifulSoup
import warnings
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend for saving plots
import matplotlib.pyplot as plt
from matplotlib.dates import DateFormatter

# Ignore all warnings
warnings.filterwarnings("ignore", category=FutureWarning)


# ============================================================
# Define Graphing Function
# ============================================================
def make_graph(stock_data, revenue_data, stock):
    """
    This function takes a dataframe with stock data (must contain Date and Close columns),
    a dataframe with revenue data (must contain Date and Revenue columns),
    and the name of the stock.
    """
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 8), sharex=False)
    fig.suptitle(f"{stock} Stock Data", fontsize=16, fontweight='bold')

    # --- Stock Price Plot ---
    stock_data_specific = stock_data[stock_data['Date'] <= '2021-06-14']
    ax1.plot(stock_data_specific['Date'], stock_data_specific['Close'], color='tab:blue', linewidth=1.5)
    ax1.set_ylabel("Price (USD)", fontsize=12)
    ax1.set_title("Historical Share Price", fontsize=13)
    ax1.grid(True, alpha=0.3)
    ax1.xaxis.set_major_formatter(DateFormatter('%Y'))

    # --- Revenue Plot ---
    revenue_data_specific = revenue_data[revenue_data['Date'] <= '2021-04-30']
    ax2.plot(revenue_data_specific['Date'], revenue_data_specific['Revenue'], color='tab:green', linewidth=1.5)
    ax2.set_ylabel("Revenue (USD in Millions)", fontsize=12)
    ax2.set_xlabel("Date", fontsize=12)
    ax2.set_title("Historical Revenue", fontsize=13)
    ax2.grid(True, alpha=0.3)
    ax2.xaxis.set_major_formatter(DateFormatter('%Y'))

    plt.tight_layout()
    filename = f"{stock}_stock_graph.png"
    plt.savefig(filename, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Graph saved as {filename}")


# ============================================================
# Question 1: Use yfinance to Extract Stock Data (Tesla)
# ============================================================
print("=" * 60)
print("Question 1: Use yfinance to Extract Tesla Stock Data")
print("=" * 60)

# Using the Ticker function, enter the ticker symbol of the stock
# we want to extract data on to create a ticker object.
# The stock is Tesla and its ticker symbol is TSLA.
tesla = yf.Ticker("TSLA")

# Using the ticker object and the function history, extract stock
# information and save it in a dataframe named tesla_data.
# Set the period parameter to "max" so we get information for the
# maximum amount of time.
tesla_data = tesla.history(period="max")

# If history returned empty, try yf.download as fallback
if tesla_data.empty:
    print("Ticker.history returned empty, using yf.download fallback...")
    tesla_data = yf.download("TSLA", period="max")

# Reset the index using the reset_index(inplace=True) function on
# the tesla_data DataFrame and display the first five rows.
tesla_data.reset_index(inplace=True)

# Flatten multi-level columns if present
if isinstance(tesla_data.columns, pd.MultiIndex):
    tesla_data.columns = [col[0] if col[1] == '' or col[1] == 'TSLA' else col[0] for col in tesla_data.columns]

print("\nFirst 5 rows of tesla_data:")
print(tesla_data.head())
print()


# ============================================================
# Question 2: Use Webscraping to Extract Tesla Revenue Data
# ============================================================
print("=" * 60)
print("Question 2: Use Webscraping to Extract Tesla Revenue Data")
print("=" * 60)

# Use the requests library to download the webpage
url_tesla = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/revenue.htm"
html_data = requests.get(url_tesla).text

# Parse the html data using beautiful_soup using parser i.e html5lib or html.parser
soup = BeautifulSoup(html_data, "html.parser")

# Using BeautifulSoup or the read_html function extract the table
# with Tesla Revenue and store it into a dataframe named tesla_revenue.
# The dataframe should have columns Date and Revenue.
tesla_revenue = pd.read_html(str(soup), match="Tesla Quarterly Revenue")[0]
tesla_revenue.columns = ["Date", "Revenue"]

# Remove the comma and dollar sign from the Revenue column
tesla_revenue["Revenue"] = tesla_revenue["Revenue"].str.replace(r',|\$', '', regex=True)

# Remove any null or empty strings in the Revenue column
tesla_revenue.dropna(inplace=True)
tesla_revenue = tesla_revenue[tesla_revenue['Revenue'] != ""]

# Convert Revenue to numeric
tesla_revenue["Revenue"] = pd.to_numeric(tesla_revenue["Revenue"])

# Display the last 5 rows of the tesla_revenue dataframe
print("\nLast 5 rows of tesla_revenue:")
print(tesla_revenue.tail())
print()


# ============================================================
# Question 3: Use yfinance to Extract Stock Data (GameStop)
# ============================================================
print("=" * 60)
print("Question 3: Use yfinance to Extract GameStop Stock Data")
print("=" * 60)

# Using the Ticker function, enter the ticker symbol of the stock
# we want to extract data on to create a ticker object.
# The stock is GameStop and its ticker symbol is GME.
gme = yf.Ticker("GME")

# Using the ticker object and the function history, extract stock
# information and save it in a dataframe named gme_data.
# Set the period parameter to "max".
gme_data = gme.history(period="max")

# If history returned empty, try yf.download as fallback
if gme_data.empty:
    print("Ticker.history returned empty, using yf.download fallback...")
    gme_data = yf.download("GME", period="max")

# Reset the index using the reset_index(inplace=True) function on
# the gme_data DataFrame and display the first five rows.
gme_data.reset_index(inplace=True)

# Flatten multi-level columns if present
if isinstance(gme_data.columns, pd.MultiIndex):
    gme_data.columns = [col[0] if col[1] == '' or col[1] == 'GME' else col[0] for col in gme_data.columns]

print("\nFirst 5 rows of gme_data:")
print(gme_data.head())
print()


# ============================================================
# Question 4: Use Webscraping to Extract GME Revenue Data
# ============================================================
print("=" * 60)
print("Question 4: Use Webscraping to Extract GME Revenue Data")
print("=" * 60)

# Use the requests library to download the webpage
url_gme = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/stock.html"
html_data_2 = requests.get(url_gme).text

# Parse the html data using beautiful_soup using parser i.e html5lib or html.parser
soup_gme = BeautifulSoup(html_data_2, "html.parser")

# Using BeautifulSoup or the read_html function extract the table
# with GameStop Revenue and store it into a dataframe named gme_revenue.
# The dataframe should have columns Date and Revenue.
# Make sure the comma and dollar sign is removed from the Revenue column.
gme_revenue = pd.read_html(str(soup_gme), match="GameStop Quarterly Revenue")[0]
gme_revenue.columns = ["Date", "Revenue"]

# Remove the comma and dollar sign, and null or empty strings from the Revenue column
gme_revenue["Revenue"] = gme_revenue["Revenue"].str.replace(r',|\$', '', regex=True)
gme_revenue.dropna(inplace=True)
gme_revenue = gme_revenue[gme_revenue['Revenue'] != ""]

# Convert Revenue to numeric
gme_revenue["Revenue"] = pd.to_numeric(gme_revenue["Revenue"])

# Display the last 5 rows of the gme_revenue dataframe
print("\nLast 5 rows of gme_revenue:")
print(gme_revenue.tail())
print()


# ============================================================
# Question 5: Plot Tesla Stock Graph
# ============================================================
print("=" * 60)
print("Question 5: Plot Tesla Stock Graph")
print("=" * 60)

# Use the make_graph function to graph the Tesla Stock Data,
# also provide a title for the graph.
# Note the graph will only show data up to June 2021.

# Convert Date columns to datetime
tesla_data['Date'] = pd.to_datetime(tesla_data['Date'])
tesla_revenue['Date'] = pd.to_datetime(tesla_revenue['Date'])

# Remove timezone info if present
if tesla_data['Date'].dt.tz is not None:
    tesla_data['Date'] = tesla_data['Date'].dt.tz_localize(None)

make_graph(tesla_data, tesla_revenue, 'Tesla')


# ============================================================
# Question 6: Plot GameStop Stock Graph
# ============================================================
print("=" * 60)
print("Question 6: Plot GameStop Stock Graph")
print("=" * 60)

# Use the make_graph function to graph the GameStop Stock Data,
# also provide a title for the graph.
# The structure to call the make_graph function is
# make_graph(gme_data, gme_revenue, 'GameStop')
# Note the graph will only show data up to June 2021.

# Convert Date columns to datetime
gme_data['Date'] = pd.to_datetime(gme_data['Date'])
gme_revenue['Date'] = pd.to_datetime(gme_revenue['Date'])

# Remove timezone info if present
if gme_data['Date'].dt.tz is not None:
    gme_data['Date'] = gme_data['Date'].dt.tz_localize(None)

make_graph(gme_data, gme_revenue, 'GameStop')


print("\n" + "=" * 60)
print("Assignment Complete!")
print("=" * 60)
print("Generated files:")
print("  - Tesla_stock_graph.png")
print("  - GameStop_stock_graph.png")
