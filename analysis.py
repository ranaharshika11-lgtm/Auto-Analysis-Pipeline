import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, MinMaxScaler, LabelEncoder
import io 
def load_data(uploaded_file):
    try:
        if uploaded_file.name.endswith('.csv'):
         return pd.readcsv(uploaded_file)
        elif uploaded_file.name.endswith(['.xls','.xlxs']):
         return pd.read_excel(uploaded_file)
        else:
         return None
    except Exception as e:
      raise ValueError('Error loading file',e) 