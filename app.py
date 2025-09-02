

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(layout='wide',page_title='Startup Analysis')

df= pd.read_csv("/content/startup_clean.csv")
df['date'] = pd.to_datetime(df['date'], errors='coerce')
df['month']=df['date'].dt.month
df['Year']=df['date'].dt.year


def load_startup_detail(startup):
  st.header(startup)
  st.divider()
  col9,col10=st.columns(2)
  with col9:
    st.subheader("Industry")
    st.write(list(df[df['startup']==startup]['vertical'].unique()))
  with col10:
    st.subheader("SubIndustry")
    st.write(list(df[df['startup']==startup]['subvertical'].unique()))

  st.subheader("Location")
  date=df[df['startup']==startup][["city",'amount']]
  st.dataframe(date)


  st.subheader("Funding Round")
  col11,col12,col13 = st.columns(3)
  with col11:
    st.write("**stage**")
    st.table(df[df['startup']==startup]['round'].unique())

  with col12:
    st.write("**investor**")
    st.table(df[df['startup']==startup]['investors'])

  with col13:
    st.write("**date**")
    st.table(df[df['startup']==startup]['date'])

  st.subheader("Similar Startups")
  startup_info = df[df['startup'] == startup].iloc[0]

  similar_startups = df[
      (df['vertical'] == startup_info['vertical']) &
      (df['subvertical'] == startup_info['subvertical']) &
      (df['startup'] != startup)
  ][['startup','vertical','subvertical','city','investors','amount']]

  if not similar_startups.empty:
      st.dataframe(similar_startups.reset_index(drop=True))
  else:
      st.warning("No similar startups found for this industry & subindustry.")









#overall analysis
def load_overall_analysis():
  st.title('Overall Analysis')

  # total amount invested on stratup
  total=round(df['amount'].sum())
  #max funding got by startup
  max_funding=df.groupby('startup')['amount'].max().sort_values(ascending=False).head(1).values[0]

  #AVG funding invested
  avg_funding=df.groupby('startup')['amount'].sum().mean()
  #total startup
  total_startup=df['startup'].nunique()

  col1,col2,col3,col4=st.columns(4)
  with col1:
    st.metric('Total',str(total)+' Cr')
  with col2:
    st.metric('Maximum Funding',str(max_funding)+' Cr')
  with col3:
    st.metric('Average',str(round(avg_funding))+' Cr')
  with col4:
    st.metric('Funded Startups',str(total_startup))

  st.header('MoM graph')
  select=st.selectbox('Select type',['Amount','Count'])
  if select == 'Amount':
    temp_df=df.groupby(['Year','month'])['amount'].sum().reset_index()
  else:
    temp_df=df.groupby(['Year','month'])['amount'].count().reset_index()
  temp_df['x_axis']=temp_df['month'].astype('str') + '-' + temp_df['Year'].astype('str')
  fig5,ax5=plt.subplots()
  ax5.plot(temp_df['x_axis'],temp_df['amount'])
  st.pyplot(fig5)

  st.header('Top Sectors')
  col5,col6=st.columns(2)
  with col5:
    sectorsum=df.groupby('vertical')['amount'].sum().sort_values(ascending=False).head(20)
    st.write('Amount -> Top 20')
    fig6,ax6=plt.subplots()
    ax6.pie(sectorsum,labels=sectorsum.index,autopct="%0.01f%%")
    st.pyplot(fig6)
  with col6:
    sectorcount=df.groupby('vertical')['amount'].count().sort_values(ascending=False).head(20)
    st.write('Count -> Top 20')
    fig7,ax7=plt.subplots()
    ax7.pie(sectorcount,labels=sectorcount.index,autopct="%0.01f%%")
    st.pyplot(fig7)

  st.subheader("Types of Fundings")
  st.dataframe(df.groupby('round')['round'].count())

  st.subheader("City wise Fundings")
  st.dataframe(df.groupby('city')['city'].count())

  #Top Startups
  st.header('Startup Analysis')
  col7,col8 =st.columns(2)
  with col7:
    year=sorted(df['Year'].unique())
    select_year=st.selectbox('Select Year',year)
    Yearly_data = (df[df['Year']==select_year].groupby('startup')['amount'].sum().sort_values(ascending=False).head(5))
    st.subheader(f"Top Startups in {select_year}")
    fig8,ax8=plt.subplots()
    ax8.bar(Yearly_data.index,Yearly_data.values)
    st.pyplot(fig8)
  with col8:
    overall_year_data=df.groupby('startup')['amount'].sum().sort_values(ascending=False).head(8)
    st.subheader('Overall Top Startups')
    fig9,ax9=plt.subplots()
    ax9.bar(overall_year_data.index,overall_year_data.values)
    st.pyplot(fig9)

  st.header("Top Investors")
  Investor_data=df.groupby('investors')['amount'].sum().sort_values(ascending=False).head()
  fig10,ax10=plt.subplots()
  ax10.bar(Investor_data.index,Investor_data.values,color='skyblue',width=0.7)
  st.pyplot(fig10)


#load investor details
def load_investor_detail(Investor):
  st.title('Investor Analysis')
  st.title(Investor)
  #load the recent 5 investments
  last5_df=df[df['investors'].str.contains(Investor)].head()[['date','startup','vertical','city','round','amount']]
  st.subheader('Most Recent Investments')
  st.dataframe(last5_df)

  col1,col2=st.columns(2)
  col3,col4=st.columns(2)
  col5,col6=st.columns(2)
  with col1:
    #Biggest investments
    Big_series=df[df['investors'].str.contains(Investor)].groupby('startup')['amount'].sum().sort_values(ascending=False).head()
    st.subheader('Biggest Investments')
    fig,ax=plt.subplots()
    ax.bar(Big_series.index,Big_series.values)
    st.pyplot(fig)
  with col2:
    vertical_series=df[df['investors'].str.contains(Investor)].groupby('vertical')['amount'].sum()
    st.subheader('Sector Invested in')
    fig1,ax1=plt.subplots()
    ax1.pie(vertical_series,labels=vertical_series.index,autopct="%0.01f%%")
    st.pyplot(fig1)

  with col3:
    stage_series=df[df['investors'].str.contains(Investor)].groupby('round')['amount'].sum()
    st.subheader('Stage Invested with')
    fig2,ax2=plt.subplots()
    ax2.pie(stage_series,labels=stage_series.index,autopct="%0.01f%%")
    st.pyplot(fig2)

  with col4:
    city_series=df[df['investors'].str.contains(Investor)].groupby('city')['amount'].sum()
    st.subheader('City Invested in')
    fig3,ax3=plt.subplots()
    ax3.pie(city_series,labels=city_series.index,autopct="%0.01f%%")
    st.pyplot(fig3)

  #graph chart investor
  with col5:

    year_series=df[df['investors'].str.contains(Investor)].groupby('Year')['amount'].sum()
    st.subheader('YOY Investment')
    fig4,ax4=plt.subplots()
    ax4.plot(year_series.index,year_series.values)
    st.pyplot(fig4)







st.sidebar.title("Startup Funding Analysis")
option=st.sidebar.selectbox('Select one',['Overall Analysis','Startup','Investor'])


if option == 'Overall Analysis':
    load_overall_analysis()
elif option == 'Startup':
  selected_startup=st.sidebar.selectbox('Select Startup',sorted(df['startup'].unique().tolist()))
  bt1=st.sidebar.button('Find Startup Details')
  st.title("Startup Analysis")
  if bt1:
    load_startup_detail(selected_startup)
else:
  selected_investor=st.sidebar.selectbox('Select Investor',sorted(set(df.investors.str.split(',').sum())))
  bt2=st.sidebar.button('Find Investor Details')
  if bt2:
    load_investor_detail(selected_investor)
