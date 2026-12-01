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
def get_eda_summary(df):
     buffer=io.StringIO()
    df.info(buf=buffer)
    info_str=buffer.getvalue()
    missing_df = pd.DataFrame( 
      {'Column':df.columns,'Data Type':df.dtypes.values,'Missing Values':df.isnull().sum().values,
    'Missing(%)': np.round(df.isnull().sums().values/len(df)*100,2),'Unique Values': df.nunique().values})
    return{
         "shape":df.shape,"duplicates":df.duplicated().sum(),"info":into_str,"missing_summary":missing_df,"numeric_desc":
         df.describe().T
 if not df.select_dtypes(include=np.number).empty else
 pd.DataFrame(),"categorial_desc":df.describe(include=['object','category']).T
         if not df.select_dtypes(include=['object','category']).empty else pd.DataFrame()}









         




