import streamlit as st
import pandas as pd
import joblib

# 1. SETUP & MODEL LOADING
st.set_page_config(page_title="CSV Batch Predictor", layout="wide")
st.title("📂 Bulk Student Predictor")

@st.cache_resource
def load_assets():
    try:
        model = joblib.load('student_model.pkl')
        cols = joblib.load('model_columns.pkl')
        return model, cols
    except:
        return None, None

model, model_cols = load_assets()

# 2. FILE UPLOADER
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    # Read the uploaded data
    df = pd.read_csv(uploaded_file)
    
    st.subheader("📋 Preview of Uploaded Data")
    st.write(df.head()) # Shows the first 5 rows

    # 3. VERIFY COLUMNS
    # Your model expects 'reading score' and 'writing score'
    if 'reading score' in df.columns and 'writing score' in df.columns:
        
        if st.button("🚀 Predict All Math Scores"):
            # Feature Engineering on the whole table at once!
            df['total_score'] = df['reading score'] + df['writing score']
            df['skill_gap'] = (df['reading score'] - df['writing score']).abs()
            
            # Prepare data for model (matching Kaggle columns)
            # This fills missing columns with 0 if your model had dummy variables
            X = df.reindex(columns=model_cols, fill_value=0)
            
            # Batch Prediction
            predictions = model.predict(X)
            df['Predicted_Math_Score'] = predictions
            
            st.divider()
            st.success("✅ Predictions Complete!")
            
            # Show the results
            st.subheader("🎯 Results Table")
            st.dataframe(df[['reading score', 'writing score', 'Predicted_Math_Score']])
            
            # 4. DOWNLOAD OPTION
            csv_result = df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="Download Results as CSV",
                data=csv_result,
                file_name="student_predictions.csv",
                mime="text/csv",
            )
    else:
        st.error("Error: CSV must have 'reading score' and 'writing score' columns.")

else:
    st.info("Please upload a CSV file to begin. Make sure it has 'reading score' and 'writing score' columns.")