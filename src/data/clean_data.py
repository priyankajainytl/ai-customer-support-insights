import pandas as pd
import re


# 🔹 Clean individual text
def clean_text(text):
    if not isinstance(text, str):
        return ""

    text = text.lower()
    text = re.sub(r"\s+", " ", text)  # remove extra spaces
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)  # remove special chars
    return text.strip()


# 🔹 Main cleaning function
def clean_dataset(df):
    # Keep only required columns
    required_cols = [
        "Complaint ID",
        "Date received",
        "Product",
        "Issue",
        "Consumer complaint narrative"
    ]

    df = df[required_cols]

    # Rename columns (easier to use later)
    df = df.rename(columns={
        "Complaint ID": "ticket_id",
        "Date received": "date",
        "Consumer complaint narrative": "text"
    })

    # Remove rows with no complaint text
    df = df[df["text"].notnull()]

    # Remove very short complaints (low quality)
    df = df[df["text"].str.len() > 50]

    # Clean text column
    df["clean_text"] = df["text"].apply(clean_text)

    # Convert date to datetime
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # Drop rows with invalid dates
    df = df.dropna(subset=["date"])

    return df


# 🔹 Main execution
if __name__ == "__main__":
    print("📥 Loading data...")

    df = pd.read_csv("data/raw/complaints_sample.csv")

    print("🔍 Original shape:", df.shape)

    df_clean = clean_dataset(df)

    print("✅ Cleaned shape:", df_clean.shape)

    # Sample for faster processing (optional but recommended)
    df_sample = df_clean.sample(n=10000, random_state=42)

    # Save cleaned dataset
    output_path = "data/processed/cleaned_data.csv"
    df_sample.to_csv(output_path, index=False)

    print(f"💾 Saved cleaned data to: {output_path}")