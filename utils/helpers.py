import pandas as pd
import numpy as np
from datetime import datetime

def format_number(num):
    """Format large numbers with commas"""
    if pd.isna(num):
        return "N/A"
    if isinstance(num, float):
        return f"{num:,.2f}"
    return f"{num:,}"

def detect_date_columns(df):
    """Try to detect date columns"""
    date_cols = []
    for col in df.columns:
        if 'date' in col.lower() or 'time' in col.lower():
            date_cols.append(col)
        else:
            # Try converting to datetime
            try:
                pd.to_datetime(df[col])
                date_cols.append(col)
            except:
                pass
    return date_cols

def get_sample_data(domain):
    """Generate sample data for testing"""
    np.random.seed(42)
    
    if domain == "E-commerce Sales":
        return pd.DataFrame({
            'order_id': range(1, 101),
            'product_category': np.random.choice(['Electronics', 'Clothing', 'Books', 'Home', 'Toys'], 100),
            'price': np.random.uniform(10, 500, 100),
            'quantity': np.random.randint(1, 10, 100),
            'customer_rating': np.random.randint(1, 6, 100),
            'order_date': pd.date_range('2024-01-01', periods=100, freq='D')
        })
    
    elif domain == "Banking Transactions":
        return pd.DataFrame({
            'transaction_id': range(1, 101),
            'account_type': np.random.choice(['Savings', 'Checking', 'Business', 'Student'], 100),
            'amount': np.random.uniform(10, 10000, 100),
            'transaction_type': np.random.choice(['Deposit', 'Withdrawal', 'Transfer', 'Payment'], 100),
            'balance': np.random.uniform(100, 50000, 100),
            'date': pd.date_range('2024-01-01', periods=100, freq='D')
        })
    
    else:  # Healthcare
        return pd.DataFrame({
            'patient_id': range(1, 101),
            'age': np.random.randint(18, 85, 100),
            'gender': np.random.choice(['Male', 'Female'], 100),
            'bmi': np.random.uniform(18, 40, 100),
            'blood_pressure': np.random.randint(90, 180, 100),
            'cholesterol': np.random.randint(150, 300, 100),
            'diagnosis': np.random.choice(['Healthy', 'Diabetes', 'Hypertension', 'Heart Disease'], 100),
            'admission_date': pd.date_range('2024-01-01', periods=100, freq='D')
        })