import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ── Load & clean ──────────────────────────────────────────────────────────────
df = pd.read_csv('fcc-forum-pageviews.csv')
df['date'] = pd.to_datetime(df['date'])
df.set_index('date', inplace=True)

lower_limit = df['value'].quantile(0.025)
upper_limit = df['value'].quantile(0.975)
df_cleaned = df[(df['value'] >= lower_limit) & (df['value'] <= upper_limit)]


# ── Line Plot ─────────────────────────────────────────────────────────────────
def draw_line_plot():
    df_copy = df_cleaned.copy()

    fig = plt.figure(figsize=(15, 8))
    df_copy.plot(kind='line', ax=fig.add_subplot(1, 1, 1))

    plt.title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    plt.xlabel('Date')
    plt.ylabel('Page Views')

    plt.savefig('line_plot.png')
    plt.show()
    return fig


# ── Bar Plot ──────────────────────────────────────────────────────────────────
def draw_bar_plot():
    df_copy = df_cleaned.copy()
    df_copy['year']  = df_copy.index.year
    df_copy['month'] = df_copy.index.month

    df_final = df_copy.groupby(['year', 'month'])['value'].mean().unstack()
    df_final.columns = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                        'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

    fig = plt.figure(figsize=(15, 8))
    ax  = fig.add_subplot(1, 1, 1)

    df_final.plot(kind='bar', ax=ax)

    ax.set_title('Average Daily Page Views for Each Month Grouped by Year')
    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    ax.legend(title='Months')

    plt.savefig('bar_plot.png')
    plt.show()
    return fig


# ── Box Plot ──────────────────────────────────────────────────────────────────
def draw_box_plot():
    df_copy = df_cleaned.copy()
    df_copy['year']  = df_copy.index.year
    df_copy['month'] = df_copy.index.strftime('%b')

    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
              'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

    fig = plt.figure(figsize=(15, 6))

    ax1 = fig.add_subplot(1, 2, 1)
    sns.boxplot(x='year', y='value', data=df_copy, ax=ax1)
    ax1.set_title('Year-wise Box Plot (Trend)')
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Page Views')

    ax2 = fig.add_subplot(1, 2, 2)
    sns.boxplot(x='month', y='value', data=df_copy, order=months, ax=ax2)
    ax2.set_title('Month-wise Box Plot (Seasonality)')
    ax2.set_xlabel('Month')
    ax2.set_ylabel('Page Views')

    plt.savefig('box_plot.png')
    plt.show()
    return fig


# ── Run ───────────────────────────────────────────────────────────────────────
draw_line_plot()
draw_bar_plot()
draw_box_plot()