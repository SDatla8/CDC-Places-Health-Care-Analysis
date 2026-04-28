import streamlit as st
import pandas as pd
import altair as alt
import matplotlib.pyplot as plt
st.title("America's Hidden Health Crisis: How Obesity and Diabetes Are Devastating U.S. Counties")
st.write("By: Sree Datla")
st.write("""
Each year, the CDC looks at the health of all of the counties in the United States to see how well people are staying healthy. 
They are consistently surprised at how unevenly chronic disease is distributed throughout the country. 
For example, they find that many counties' rates of diabetes are more than twice as high as the national average, and they are also some of the counties with the highest rates of obesity. 
This article examines the relationship between chronic disease and the distribution of chronic disease throughout the United States and examines how this distribution will look on a map.
""")
@st.cache_data
def load_data():
    url = 'https://data.cdc.gov/resource/swc5-untb.csv?$limit=50000'
    df = pd.read_csv(url)
    df_diabetes = df[df['measure'] == 'Diagnosed diabetes among adults'][['locationname', 'stateabbr', 'data_value']].rename(columns={'data_value': 'diabetes'})
    df_obesity = df[df['measure'] == 'Obesity among adults'][['locationname', 'data_value']].rename(columns={'data_value': 'obesity'})
    df_mental = df[df['measure'] == 'Frequent mental distress among adults'][['locationname', 'data_value']].rename(columns={'data_value': 'mental_distress'})
    df_smoking = df[df['measure'] == 'Current cigarette smoking among adults'][['locationname', 'data_value']].rename(columns={'data_value': 'smoking'})
    merged = df_diabetes.merge(df_obesity, on='locationname')
    merged = merged.merge(df_mental, on='locationname')
    merged = merged.merge(df_smoking, on='locationname')
    merged = merged.dropna()
    return merged
df = load_data()
st.write("""
The USA has two significant types of chronic diseases: obesity and diabetes. Obesity is one risk factor that leads to type II diabetes, which means whenever an area has higher rates of obesity, chances are high that they will also see an increase in the number of individuals diagnosed with type II diabetes. This is more than just about health care; it’s geographic as well. The counties that are impacted most severely tend to be located within certain regions, generally in the Deep South and parts of Appalachia, both of which are significantly lacking healthy food access, adequate medical services, and sufficient job opportunities. You can use the interactive chart below to visualize this data for yourself.
""")
st.subheader("Interactive Dashboard: Obesity vs. Diabetes Across U.S. Counties")
st.write("Click and drag on the left chart to select states and obesity ranges. The right chart will update to show only the diabetes rates for those selected counties.")
alt.data_transformers.disable_max_rows()
df_subset = df[['stateabbr', 'obesity', 'diabetes']].copy()
brush = alt.selection_interval(encodings=['x', 'y'])
chart1 = alt.Chart(df_subset).mark_rect().encode(
    alt.X('obesity:Q', bin=alt.Bin(maxbins=15), axis=alt.Axis(title='Obesity Prevalence (%)')),
    alt.Y('stateabbr:O', axis=alt.Axis(title='State')),
    alt.Color('count()', scale=alt.Scale(scheme='blues'), legend=alt.Legend(title='County Count'))
).properties(
    width=350,
    height=500,
    title='Driver: Obesity Rate by State'
).add_params(
    brush
)
chart2 = alt.Chart(df_subset).mark_bar().encode(
    alt.X('diabetes:Q', bin=alt.Bin(maxbins=20), axis=alt.Axis(title='Diabetes Prevalence (%)')),
    alt.Y('count()', axis=alt.Axis(title='Number of Counties')),
    alt.Color('count()', scale=alt.Scale(scheme='oranges'), legend=None)
).properties(
    width=350,
    height=500,
    title='Driven: Diabetes Distribution for Selected Counties'
).transform_filter(
    brush
)
dashboard = chart1 | chart2
st.altair_chart(dashboard, use_container_width=False)
st.write("""
From this data, there has been approximately the same pattern found in those three states, Mississippi, West Virginia and Louisiana show evidence of having a high number of counties experiencing high rates of both obesity and diabetes.
In contrast, several States that appear to be located at the other end of the overall scale are Colorado, Hawaii. This conclusion is based on prior research which supports the finding that the characteristics of food environments; income level and access to healthcare all play a role affecting why States are experiencing conditions with whatever rates these counties exist.
This data provides clear indications of which communities may require additional assistance.
""")
st.subheader("Contextual Visualization 1: Distribution of Diabetes Rates Across All Counties")
st.write("This histogram shows how diabetes prevalence is spread across all U.S. counties. Most counties sit around 10-13% but the long right tail shows that some communities are dealing with rates well above 20%.")
fig1, ax1 = plt.subplots()
df['diabetes'].dropna().plot(kind='hist', bins=40, ax=ax1, color='steelblue')
ax1.set_xlabel('Diabetes Prevalence (%)')
ax1.set_ylabel('Number of Counties')
ax1.set_title('Distribution of County-Level Diabetes Prevalence')
st.pyplot(fig1)
st.write("Source: CDC PLACES 2025 Release. https://data.cdc.gov/resource/swc5-untb.csv")
st.subheader("Contextual Visualization 2: Obesity vs. Diabetes Scatter Plot")
st.write("Each dot is one U.S. county. The upward trend confirms that counties with higher obesity rates also tend to have higher diabetes rates, but there is meaningful spread — not every high-obesity county has the same diabetes outcome, which points to other factors at play.")
fig2, ax2 = plt.subplots()
ax2.scatter(df['obesity'], df['diabetes'], alpha=0.3, color='darkorange')
ax2.set_xlabel('Obesity Prevalence (%)')
ax2.set_ylabel('Diabetes Prevalence (%)')
ax2.set_title('Obesity vs. Diabetes by County')
st.pyplot(fig2)
st.write("Source: CDC PLACES 2025 Release. https://data.cdc.gov/resource/swc5-untb.csv")
st.subheader("About the Data")
st.write("""
All data comes from the CDC PLACES 2025 release, which provides model-based estimates 
of health outcomes for every county in the United States. The estimates are built using 
the Behavioral Risk Factor Surveillance System (BRFSS) combined with U.S. Census data.

Data source: https://data.cdc.gov/resource/swc5-untb.csv
The two contextual visualizations above were created by the author using the same dataset.
""")