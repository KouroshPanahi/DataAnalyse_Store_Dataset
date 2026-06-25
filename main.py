import marimo

__generated_with = "0.23.10"
app = marimo.App(width="medium")


@app.cell
def _():
    # Imports

    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    import seaborn as sns
    import marimo as mo

    return mo, pd


@app.cell
def _(pd):
    # Reading Dataset
    maindf = pd.read_excel('Store.xlsx')
    maindf
    return (maindf,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <h1>Data Understanding:
    """)
    return


@app.cell
def _(maindf):
    # Columns type
    maindf.info()
    return


@app.cell
def _(maindf):
    # Count of empty cells
    maindf.isnull().sum()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    <h1>Data Cleaning:</h1>
    """)
    return


@app.cell
def _(maindf):
    # Clean useless rules
    maindf.dropna(subset=['CustomerID'],inplace=True)
    maindf.isnull().sum()
    return


@app.cell
def _(maindf):
    maindf[maindf['UnitPrice'] == 0]
    return


if __name__ == "__main__":
    app.run()
