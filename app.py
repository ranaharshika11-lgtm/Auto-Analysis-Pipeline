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
       st.session_state.pipeline_logs=["Loaded",uploaded_file.name,df.shape[0],"rows",
                                       df.shape[1],"columns"]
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
  
      
  








  
