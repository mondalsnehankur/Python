'''
Practical 8:- Design a web application to explore the different graphs using layouts
'''

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import json

# PAGE CONFIGURATION
st.set_page_config(page_title="Temperature Dashboard", page_icon="🌡️", layout="wide")

# THEME DETECTION
dark_mode = st.get_option("theme.base") == "dark"

if dark_mode:
    bg_color = "#0E1117"
    card_color = "#1E293B"
    text_color = "#F1F5F9"
    border_color = "#334155"
    grid_color = "#475569"
else:
    bg_color = "#F4F7FB"
    card_color = "#FFFFFF"
    text_color = "#183B66"
    border_color = "#DCE5F0"
    grid_color = "#CBD5E1"

# CUSTOM CSS
st.markdown(f"""
<style>
.stApp {{
    background-color: {bg_color};
    color: {text_color};
}}

[data-testid="stAppViewContainer"] {{
    background-color: {bg_color};
}}

[data-testid="stSidebar"] {{
    background-color: {card_color};
}}

h1, h2, h3, p, label, .stMarkdown {{
    color: {text_color};
}}

[data-testid="stMetric"] {{
    background-color: {card_color};
    padding: 18px;
    border-radius: 12px;
    border: 1px solid {border_color};
    box-shadow: 0 2px 6px rgba(0,0,0,0.08);
}}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"],
[data-testid="stMetricDelta"] {{
    color: {text_color} !important;
}}

[data-testid="stVerticalBlockBorderWrapper"] {{
    border-color: {border_color};
    border-radius: 12px;
}}

hr {{
    border-color: {border_color};
}}
</style>
""", unsafe_allow_html=True)

# PAGE TITLE
st.title("🌡️ Weekly Temperature Analysis Dashboard")
st.caption("Temperature analysis and visualization for seven days.")

# DATASET
days = [1, 2, 3, 4, 5, 6, 7]
morning_temp = [18, 19, 17, 20, 21, 19, 22]
daytime_temp = [29, 31, 28, 33, 35, 32, 36]
evening_temp = [24, 25, 23, 27, 29, 26, 30]

df = pd.DataFrame({
    "Day": days,
    "Morning": morning_temp,
    "Daytime": daytime_temp,
    "Evening": evening_temp
})

# CHART COLOURS
colors = {
    "Morning": "#3498DB",
    "Daytime": "#E67E22",
    "Evening": "#8E44AD"
}

# MATPLOTLIB THEME
plt.rcParams.update({
    "font.size": 7,
    "axes.titlesize": 9,
    "axes.labelsize": 8,
    "legend.fontsize": 7,
    "figure.facecolor": bg_color,
    "axes.facecolor": card_color,
    "text.color": text_color,
    "axes.labelcolor": text_color,
    "xtick.color": text_color,
    "ytick.color": text_color,
    "axes.edgecolor": border_color,
    "grid.color": grid_color
})

# SIDEBAR NAVIGATION
st.sidebar.title("Navigation")
page = st.sidebar.radio("Select Page", ["Dataset", "All Charts"])

# DATASET PAGE
if page == "Dataset":

    st.header("Temperature Dataset")
    st.subheader("DataFrame")
    st.dataframe(df, use_container_width=True)

    st.subheader("Dataset Table")
    st.table(df)

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Days", len(df))
    col2.metric("Highest Temperature", f"{df.iloc[:, 1:].to_numpy().max()} °C")
    col3.metric("Lowest Temperature", f"{df.iloc[:, 1:].to_numpy().min()} °C")

    st.subheader("Statistical Analysis")
    st.dataframe(df.describe(), use_container_width=True)

    st.subheader("JSON Representation")
    json_data = df.to_json(orient="records", indent=4)
    st.code(json_data, language="json")
    st.download_button("Download JSON", json_data, "temperature.json", "application/json")

# ALL CHARTS PAGE
elif page == "All Charts":

    st.header("Temperature Overview")

    # KPI CARDS
    all_temps = df[["Morning", "Daytime", "Evening"]].to_numpy()

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Average Temperature", f"{all_temps.mean():.1f} °C")
    col2.metric("Maximum Temperature", f"{all_temps.max()} °C")
    col3.metric("Minimum Temperature", f"{all_temps.min()} °C")
    col4.metric("Temperature Range", f"{all_temps.max()-all_temps.min()} °C")

    st.markdown("---")
    st.subheader("Temperature Visualizations")
    st.caption("All charts are displayed in a compact three-column grid.")

    # 1. LINE CHART
    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.subheader("1. Line Chart")
            fig, ax = plt.subplots(figsize=(3.5, 2.3))
            for name in colors: ax.plot(days, df[name], marker="o", color=colors[name], label=name)
            ax.set(xlabel="Days", ylabel="Temperature (°C)")
            ax.legend(facecolor=card_color, labelcolor=text_color)
            ax.grid(alpha=0.3)
            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    # 2. BAR CHART
    with col2:
        with st.container(border=True):
            st.subheader("2. Bar Chart")
            fig, ax = plt.subplots(figsize=(3.5, 2.3))
            x = np.arange(len(days))
            for i, name in enumerate(colors): ax.bar(x+(i-1)*0.25, df[name], 0.25, color=colors[name], label=name)
            ax.set(xlabel="Days", ylabel="Temperature (°C)", xticks=x, xticklabels=days)
            ax.legend(facecolor=card_color, labelcolor=text_color)
            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    # 3. HISTOGRAM
    with col3:
        with st.container(border=True):
            st.subheader("3. Histogram")
            fig, ax = plt.subplots(figsize=(3.5, 2.3))
            for name in colors: ax.hist(df[name], bins=7, alpha=0.5, color=colors[name], label=name)
            ax.set(xlabel="Temperature (°C)", ylabel="Frequency")
            ax.legend(facecolor=card_color, labelcolor=text_color)
            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    # 4. PIE CHART
    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.subheader("4. Pie Chart")
            averages = [df[name].mean() for name in colors]
            fig, ax = plt.subplots(figsize=(3.5, 2.3))
            ax.pie(averages, labels=colors.keys(), colors=colors.values(), autopct="%1.1f%%", startangle=90, textprops={"fontsize": 7, "color": text_color})
            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    # 5. SCATTER PLOT
    with col2:
        with st.container(border=True):
            st.subheader("5. Scatter Plot")
            fig, ax = plt.subplots(figsize=(3.5, 2.3))
            for name in colors: ax.scatter(days, df[name], color=colors[name], label=name)
            ax.set(xlabel="Days", ylabel="Temperature (°C)")
            ax.legend(facecolor=card_color, labelcolor=text_color)
            ax.grid(alpha=0.3)
            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    # 6. AREA CHART
    with col3:
        with st.container(border=True):
            st.subheader("6. Area Chart")
            fig, ax = plt.subplots(figsize=(3.5, 2.3))
            ax.stackplot(days, *[df[name] for name in colors], labels=colors.keys(), colors=colors.values(), alpha=0.6)
            ax.set(xlabel="Days", ylabel="Temperature (°C)")
            ax.legend(facecolor=card_color, labelcolor=text_color)
            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    # 7. BOX PLOT
    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.subheader("7. Box Plot")
            fig, ax = plt.subplots(figsize=(3.5, 2.3))
            bp = ax.boxplot([df[name] for name in colors], tick_labels=colors.keys(), patch_artist=True)
            for patch, color in zip(bp["boxes"], colors.values()): patch.set_facecolor(color)
            ax.set_ylabel("Temperature (°C)")
            ax.grid(axis="y", alpha=0.3)
            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    # 8. VIOLIN PLOT
    with col2:
        with st.container(border=True):
            st.subheader("8. Violin Plot")
            melted = df.melt(id_vars="Day", var_name="Time", value_name="Temperature")
            fig, ax = plt.subplots(figsize=(3.5, 2.3))
            sns.violinplot(data=melted, x="Time", y="Temperature", hue="Time", palette=colors, legend=False, ax=ax)
            ax.tick_params(colors=text_color)
            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    # 9. HEATMAP
    with col3:
        with st.container(border=True):
            st.subheader("9. Heatmap")
            fig, ax = plt.subplots(figsize=(3.5, 2.3))
            sns.heatmap(df.set_index("Day"), annot=True, cmap="coolwarm", fmt=".0f", ax=ax, annot_kws={"size": 7, "color": "black"})
            ax.tick_params(colors=text_color)
            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    # 10. 3D CHART
    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.subheader("10. 3D Chart")
            fig = plt.figure(figsize=(3.5, 2.8), facecolor=bg_color)
            ax = fig.add_subplot(111, projection="3d")
            for i, name in enumerate(colors): ax.plot(days, [i+1]*7, df[name], color=colors[name], label=name)
            ax.set(xlabel="Days", ylabel="Time", zlabel="Temperature (°C)")
            ax.set_yticks([1, 2, 3])
            ax.set_yticklabels(list(colors.keys()))
            ax.tick_params(colors=text_color)
            ax.xaxis.label.set_color(text_color)
            ax.yaxis.label.set_color(text_color)
            ax.zaxis.label.set_color(text_color)
            ax.legend(facecolor=card_color, labelcolor=text_color)
            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

# SIDEBAR FOOTER
st.sidebar.markdown("---")
st.sidebar.write("🌡️ Temperature Analysis Project")
st.sidebar.caption("Developed using Python and Streamlit")
