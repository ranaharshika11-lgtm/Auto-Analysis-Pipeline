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
      
with tab2:
  st.header("Automated Data Cleaning")
  st.markdown("Configure rules to remove duplicates, prune sparse columns, and impute missing values,")
  
  col1,col2=st.columns(2)
 with col1:
    remove_dups=st.checkbox("Remove Duplicate Rows", value=True)
    drop_thresh=st.slider(
       "Drop columns if missing % exceeds:"
        min_value=10, max_value=100, value=100, step=5,
        help="Set to 100% to keep all columns."
        )
 with col2:
   num_strategy=st.selectbox(
     "Missing Numerical Values Strategy",
     ["Mode","Median","Zero", "Drop Rows", "Do Nothing"]
   )
   cat_strategy=st.selectbox(
     "Missing Categorial Values Strategy",
     ["Mode","Fill with 'Unknown'", "Drop Rows", "Do Nothing"]
     )
  if st.button("Run Data Cleaning", type="primary"):
    cleaned_df=clean_df(df,remove_dups,num_strategy,cat_strategy,drop_thresh)
    st.session_state.working_df=cleaned_df
    log_action(f"Cleaned Data: Dups={remove_dups},Num={num_strategy},Cat={cat_strategy}->Shape{cleaned_df.shape}")
    st.success(f"Data cleaned! Curent shape:{cleaned_data.shape[0]} rows x {cleaned_df.shape[1]} columns")
    st.rerun()
with tab3:
  st.header("Data Preprocessing & Feature Scaling")
  st.subheader("A. Data Type Conversion")
  cols_to_convert= st.multiselect("Select columns to change data type:",df.columns.tolist())
  type_conversions={}
  if cols_to_convert:
    type_cols=st.columns(len(cols_to_convert))
    for idx,col in enumerate(cols_to_convert):
      with type_cols[idx]:
         type_conversions[col]=st.selectbox(
           f"Target type for '{col}'",
           ["Numeric (float)", "Integer (int)", "String/Categorial", "DateTime"],
           key=f"dtype_{col}"
           )
   st.divider()
   c_enc, c_scl=st.columns(2)
   wth c_enc:
     st.subheader=("B. Categorial Encoding)
     cat_candidates= df.select_dtypes(include=['object','category']).columns.tolist()
     encode_cols= st.multiselect("Select categorial columns to encode:",cat_candidates)
     encoding_method= st.radio("Encoding Method:", ["Label Encoding","One-Hot Encoding"])
   with c_scl:
     st.subheader("C. Numerical Scaling")
     num_candidates= df.select_dtypes(include=np.number).columns.tolist()
     scale_cols= st.multiselect("Select numerical columns to scale:", num_candidates)
     scaling_method= st.radio("Scaling Method:",["None","Standard Scaler (Z-score)", "Min-Max Scaler (0 to 1)"])

   if st.button("Apply Preprocessing",type="primary"):
    try:
         proc_df=preprocess_data(
                 df,type_conversions,encode_cols,encoding_method,scale_cols,scaling_method
         )
         st.session_state.working_df= proc_df
         log_action(f"Preprocessed: Types={list(type_conversions.keys())},Encoded={encode_cols},Scaled={scale_cols}")
         st.success("Preprocessing applied successfully!")
         st.rerun()
    except Exception as e:
         st.error(str(e))
 with tab4:
     st.header("Dynamic Feature Engineering & Transformation")
     st.markdown("Create new calculated columns dynamically using existing columns from your uploaded file.")
     st.subheader("Available Columns in Dateset")
     num_cols=df.select_dtypes(include=np.number).columns.tolist()
     all_cols=df.columns.tolist()
     st.info(f"Numerical Columns (Ready for Math):**'}',`{'`, `'.join(num_cols)}`")
     with st.expander("View All Column Names"):
        st.write(all_cols)

     col_name_input,col_builder=st.columns([1,2])
     with col_name_input:
         new_col_name=st.text_input("New Column Name", placeholder="e.g.,Total_Revenue or Profit_Margin")
     with col_builder:
          st.caption("Quick Formula Helper (Optional)")
          qb1,qb2,qb3=st.columns([2,1,2])
          col_a= qb1.selectbox("Column 1",[""]+num_cols, key="qb_c1")
          op=qb2.selectbox("Operator",["+","-","*","/","**"],key="qb_op")
          col_b= qb3.selectbox("Column2",[""],+ num_cols,key="qb_c2")
     default_expr=f"{col_a} {op} {col_b}" if (col_a and col_b) else ""
     expression=st.text_input(
        "Formula Expression (Supports '+','-','*','/','**',parentheses, and column names)",
        value=default_expr,
        placeholder="e.g., (Price*Quantity)-Discount"
     )
     st.caption("Note: If a column name contains spaces,wrap it in backticks like '' 'Unit Price'*Quantity''.")
     if st.button("Create New Column",type="primary")
        try:
            trans_df= apply_custom_transformation(df,new_col_name.strip(),expression)
            st.session_state.working_df=trans_df
            log_action(f"Created Column '{new_col_name}':'{expression}'")
            st.success(f"Column '{new_col_name}' created successfully!")
            st.rerun()
        except Exception as e:
            st.error(f"Formula Error: {e}")
with tab5:
      st.header("Interactive Analytics Dashboard & KPIs")
      st.subheader("1.Custom Key Performance Indicators (KPIs)")
      num_cols_dash=df.select_dtypes(include=np.number).columns.tolist()
      if num_cols_dash:
        selected_kpi_cols= st.multiselect(
          "Select numerical columns to calculate KPIs:",
          num_cols_dash,
          default=num_cols_dash[:min(3,len(num_cols_dash))]
        )
        kpi_agg=st.selectbox("Aggregation Metric:",["Sum(Total)","Mean(Average)", "Median","Maximum","Minimum"])
        if selected_kpi_cols:
          kpi_cards=st.columns(len(selected_kpi_cols))
          for idx, col in enumerate(selected_kpi_cols):
            if kpi_agg=="Sum(Total)":
              val=df[col].sum()
            elif kpi_agg=="Mean(Average)":
              val=df[col].mean()
            elif Kpi_agg=="Median":
              val=df[col].median()
            elif kpi_agg=="Maximum":
              val=df[col].max()
            else:
              val=df[col].min()
            kpi_cards[idx].metric(label=f"{kpi_agg.split()[0]} of {col}", value=f"{val:,.2f}")
        else:
          st.warning("No numerical columns available for KPI calculation.")
        st.divider()
        st.subheader("2.Chart Builder (Matplotlib & Seaborn)")
        c_type,c_x,c_y,c_hue=st.columns(4)
        chart_type=c_type.selectbox(
          "Select Chart Type"
          ["Histogram","Bar Chart","Line Chart","Scatter Plot","Box Plot","Correlation Heatmap"]
        )
        all_cols_dash=df.columns.tolist()
        x_col=c_x.selectbox("X-Axis Column",all_cols_dash) if chart_type != "Correlation Heatmap" else None
        y_col=c_y.selectbox("Y-Axis Column",["None"] + num_cols_dash) if chart_type in ["Bar Chart","Line Chart","Scatter Plot","Box Plot"] else "None"
        hue_col=c_hue.selectbox("Group/Color By (Hue)",["None"]+ all_cols_dash if chart_type != "Correlation Heatmap" else "None"
        if st.button("Add Chart to Dashboard"),type="primary"):
          st.session_state.charts.append({
            "type":chart_type,
            "x":x_col,
            "y":None if y_col =="None" else y_col,
            "hue":None if hue_col=="None" else hue_col
          }]
        if st.session_state.charts:
          if st.button("Clear All Charts")"
            st.session_state.charts=[]
            st.rerun()

          for i,chart in enumerate(st.session_state.charts):
            st.markdown(f"#### Chart {i+1}:{chart['type']}")
            fig,ax=plt.subplots(figsize=(10,4))
            sns.set_theme(style="whitegrid")

            try:
              if chart["type"]=="Histogram":
                sns.histplot(data=df,x=chart["x"],hue=chart["hue"],kde=True,ax=ax)
                elif chart["type"] == "Bar Chart":
                    if chart["y"]:
                        sns.barplot(data=df, x=chart["x"], y=chart["y"], hue=chart["hue"], ax=ax, errorbar=None)
                    else:
                        sns.countplot(data=df, x=chart["x"], hue=chart["hue"], ax=ax)
                elif chart["type"] == "Line Chart":
                    sns.lineplot(data=df, x=chart["x"], y=chart["y"], hue=chart["hue"], ax=ax)
                elif chart["type"] == "Scatter Plot":
                    sns.scatterplot(data=df, x=chart["x"], y=chart["y"], hue=chart["hue"], ax=ax)
                elif chart["type"] == "Box Plot":
                    sns.boxplot(data=df, x=chart["x"], y=chart["y"], hue=chart["hue"], ax=ax)
                elif chart["type"] == "Correlation Heatmap":
                    corr = df.select_dtypes(include=np.number).corr()
                    sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", ax=ax)

                plt.xticks(rotation=30, ha='right')
                plt.tight_layout()
                st.pyplot(fig)
                plt.close(fig)
            except Exception as e:
                st.error(f"Could not render chart: {e}")
                
with tab6:
    st.header("Export Cleaned & Transformed Dataset")
    st.markdown("Review your final dataset and download it as a CSV file.")

    st.dataframe(df.head(15), use_container_width=True)
    st.write(f"**Final Dataset Dimensions:** `{df.shape[0]}` rows × `{df.shape[1]}` columns")

    csv_data = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="⬇️ Download Processed CSV File",
        data=csv_data,
        file_name="cleaned_transformed_dataset.csv",
        mime="text/csv",
        type="primary"
    )
        
        
              
              
       
            
          
    
           
 
    
     
     
    
  
  
    
          
    
          
            













  








  
