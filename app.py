import streamlit as st 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns 
from analysis import load_data
st.set_page_config(page_title='Auto-Analysis Pipeline ',page_icon='📊',layout='wide')
st.title('📊Auto-Analysis Pipeline')
st.markdown('Upload any csv or excel file to automatically process and analyze the data set')