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
 def clean_data(df,remove_duplicates=True,num_strategy= 'Mean', cat_strategy='Mode',drop_thresh=100):
  df_clean=df.copy()
  if drop_thresh<100:
    limit=len(df_clean)*(drop_thresh/100.0)
    df_clean=df_clean.dropna(thresh=len(df_clean)-limit,axis=1)

  if remove_duplicates:
    df_clean=df_clean.drop_duplicates()

  num_cols= df_clean.select_dtypes(include=np.number).columns
  cat_cols= df_clean.select_dtypes(exclude=np.number).columns

  if num_strategy=='Drop Rows':
    df_clean=df_clean.dropna(subset=num_cols) 

  else:
    for cols in num_cols:
      if df_clean[cols].isnull().sum()>0:

        if num_strategy=='Mean':
          df_clean[cols].fillna(df_clean[cols].mean(),inplace=True)

        elif num_strategy=='Median':
            df_clean[cols].fillna(df_clean[cols].median(),inplace=True)

        elif num_strategy=='Zero':
          df_clean[cols].fillna(df_clean[cols].zero(),inplace=True)   

  if cat_strategy=='Drop Rows':
     df_clean=df_clean.dropna(subset=cat_cols)

  else:
      for cols in cat_cols:

        if df_clean[cols].isnull().sum()>0:
         
          if cat_strategy=='Mode' and not df_clean[cols].mode().empty:
            df_clean[cols].fillna(df_clean[cols].mode()[0],inplace=True)  
          else:
            df_clean[cols].fillna('unknown',inplace=True)
  return df_clean      

def preprocess_data(df,type_conversions,encode_cols,scaling_method):
    df_proc=df.copy()
    for col,target_type in type_conversions.items():
        try:
            if target_type=="Numeric("float"):
              df_proc[cols]=pd.to_numeric(df_proc[col]
               df_proc[col] = pd.to_numeric(df_proc[col], errors='coerce').fillna(0).astype(int)
            elif target_type == "String / Categorical":
                df_proc[col] = df_proc[col].astype(str)
            elif target_type == "Datetime":
                df_proc[col] = pd.to_datetime(df_proc[col], errors='coerce')
        except Exception as e:
            raise ValueError(f"Failed converting '{col}' to {target_type}: {e}")


    if encode_cols:
        if encoding_method == "Label Encoding":
            le = LabelEncoder()
            for col in encode_cols:
                df_proc[col] = le.fit_transform(df_proc[col].astype(str))
        elif encoding_method == "One-Hot Encoding":
            df_proc = pd.get_dummies(df_proc, columns=encode_cols, drop_first=True, dtype=int)

    
    if scale_cols and scaling_method != "None":
        scaler = StandardScaler() if scaling_method == "Standard Scaler (Z-score)" else MinMaxScaler()
        df_proc[scale_cols] = scaler.fit_transform(df_proc[scale_cols])

    return df_proc 
def apply_custom_transformation(df,new_col_name,expression):
    df_trans=df.copy()
    if not new_col_name or not expression:
        raise ValueError("Both new column name and formula expression are required.")
        df_trans[new_col_name]=df_trans.eval(expression)
        return df_trans
     
     









         




