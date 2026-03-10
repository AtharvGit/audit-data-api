import pandas as pd


def calculate_quality_score(total_rows, missing_values, duplicate_rows, anomaly_counts):

    total_missing = sum(missing_values.values())
    total_anomalies = sum(anomaly_counts.values())

    missing_ratio = total_missing / total_rows if total_rows else 0
    duplicate_ratio = duplicate_rows / total_rows if total_rows else 0
    anomaly_ratio = total_anomalies / total_rows if total_rows else 0

    score = 100 - (
        missing_ratio * 30 +
        duplicate_ratio * 30 +
        anomaly_ratio * 40
    ) 

    return round(max(score, 0), 2)

def process_audit_file(file):
    """
    Process uploaded audit file and return structured insights.
    """

    # Load file
    if file.filename.endswith(".csv"):
        df = pd.read_csv(file.file)
    elif file.filename.endswith(".xlsx"):
        df = pd.read_excel(file.file)
    else:
        raise ValueError("Unsupported file type. Use CSV or XLSX.")

    if df.empty:
        raise ValueError("Uploaded file is empty.")

    # Basic metrics
    total_rows = len(df)
    total_columns = len(df.columns)

    # Missing values
    missing_values = df.isnull().sum().to_dict()

    # Duplicate detection
    duplicate_count = df.duplicated().sum()

    # Numeric summary
    numeric_summary = df.describe().to_dict()

    # Simple anomaly detection (Z-score method)
    anomalies = {}
    numeric_columns = df.select_dtypes(include=["number"]).columns

    for col in numeric_columns:
        mean = df[col].mean()
        std = df[col].std()

        if std != 0:
            df[f"{col}_zscore"] = (df[col] - mean) / std
            anomaly_rows = df[df[f"{col}_zscore"].abs() > 3]
            anomalies[col] = len(anomaly_rows)
        else:
            anomalies[col] = 0

    quality_score = calculate_quality_score(total_rows, missing_values, duplicate_count, anomalies)

    insights = {
    "total_rows": total_rows,
    "total_columns": total_columns,
    "missing_values": missing_values,
    "duplicate_rows": int(duplicate_count),
    "numeric_summary": numeric_summary,
    "anomaly_counts": anomalies,
    "quality_score": quality_score
    }
    
    return insights

