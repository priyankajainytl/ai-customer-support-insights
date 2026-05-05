from ai.response_generator import generate_response
from instructional.recommendation import recommend_solution
import pandas as pd

# Import AI modules
from ai.classification import classify_ticket
from ai.sentiment import analyze_sentiment
from ai.summarization import summarize_text


def run_pipeline(input_path, output_path, limit=20):
    print("📥 Loading cleaned data...")

    df = pd.read_csv(input_path)

    print(f"🔍 Total records: {len(df)}")

    # Limit rows for testing
    df = df.head(limit)

    results = []

    print("🚀 Running AI processing...")

    for i, row in df.iterrows():
        text = row["clean_text"]

        category = classify_ticket(text)
        sentiment = analyze_sentiment(text)
        summary = summarize_text(text)

        response = generate_response(category, sentiment)
        learning = recommend_solution(category, sentiment)

        results.append({
            "ticket_id": row["ticket_id"],
            "category": category,
            "sentiment": sentiment,
            "summary": summary,
            "auto_response": response,
            "priority": learning["priority"],
            "learning_steps": " | ".join(learning["steps"])
        })

        print(f"Processed {i+1}")
    # Convert to DataFrame
    output_df = pd.DataFrame(results)

    # Save results
    output_df.to_csv(output_path, index=False)

    print(f"\n💾 Output saved to: {output_path}")
    print("🎉 Pipeline completed successfully!")


if __name__ == "__main__":
    INPUT_PATH = "data/processed/cleaned_data.csv"
    OUTPUT_PATH = "data/processed/ai_output.csv"

    run_pipeline(INPUT_PATH, OUTPUT_PATH, limit=20)
