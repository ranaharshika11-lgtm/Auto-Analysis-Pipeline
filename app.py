import streamlit as st 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns 
from analysis import load_data
st.set_page_config(page_title='Auto-Analysis Pipeline ',page_icon='📊',layout='wide')
st.title('📊Auto-Analysis Pipeline')
st.markdown('Upload any csv or excel file to automatically process and analyze the data set')
if 'raw_df' not in st.session_state:
  st.session_state.rawdf=None
if 'working_df' not in st.session_state:
  st.session_state.working_df=None  
if 'pipeline_logs' not in st.session_state:
  st.session_state.pipeline_logs=[]
if 'charts' not in st.session_state.charts:
  st.session_state.charts=[]
def log_action(message):
  st.session_state.pipeline_logs.append(message)
with st.sidebar:
  st.header('Data Injestion')
  uploaded_file=st.file_uploader('Upload your file',type=['csv','xlxs','xls'])
  if uploaded_file is not None :
    
   if st.button('Load or Reset Data',type='primary',use_container_width=True):
     try:
       df=load_data(uploaded_file)
       st.session_state.raw_df=df.copy
       st.session_state.working_df=df.copy
       st.session_state.pipeline_logs=["Loaded",uploaded_file.name,df.shape[0],"rows", df.shape[1],"columns"]
       st.session_state.charts=[]
       st.success("Dataset loaded successfully")
     
      except Exception as e:
        st.error(str(e))

st.divider()
st.subheader("Pipeline Execution Log 📊")
if st.session_state.pipeline_logs:
  for idx,log on enumerate(st.session_state.pipeline_logs,1):
    st.caption(f"{idx}.{log}")
else:
  st.caption("No operations executed yet")
  
if st.session_state.working_df is None:
  st.info("Please upload a csv or excel file from side bar")
  st.stop()

df=st.session_state.working_df
tab1,tab2,tab3,tab4,tab5,tab6=st.tags(["🧐Exploratory Data Analysis","🧹 Data Cleaning","🛠️ Pre processing",
                                      "🪄Feature transformation","🎯Visual dashboard and KPI","✨Export clean data"])
with tab1:
  st.header("🧐Exploratory Data Analysis")
  eda=get_eda_summary(df)
  c1,c2,c3,c4=st.columns(4)
  c1.matric("Total Rows",f"{eda["shape"][0]:,}")
  c2.matric("Total Columns",f"{eda["shape"][1]:,}")
  c3.matric("Duplicate Rows",f"{eda["duplicate"]:,}")
  c4.matric("Total Missing Cells",f"{df.isnull().sum().sum():,}")
  st.subheader("Data Preview")
  st.dataframe(df.head(10),use_container_width=True)
  col_left,col_right=st.columms2()
  with col_left:
    st.subheader("Columns schema & Missing Values")
    st.dataframe(eda["missing_summary"],use_container_width=True
                 
  with col_right:
    st.subheader("Pandas.info()Output")
    st.text(eda["info"]
    st.subheader("Statistical Summary("Numerical Columns)")
      if not eda["numeric_desc"].empty:
        st.dataframe(eda["numeric_desc"],use_container_width=True)
      elses:
        st.info("No numerical columns detected")
        st.subheader("Categorical Summary")
      if not eda["categorical_desc"].empty:
        st.dataframe(eda["categorical_desc"],use_container_width=True)
      
with tab12:
  st.header("Automated Data Cleaning")
  st.markdown("Configure rules to remove duplicates, prune sparse columns, and impute missing values,")
  
  col1,col2
  with col1:
  remove_dups=st.checkbox("Remove Duplicate Rows"
  
  
    
          
    
          
            













  








  
