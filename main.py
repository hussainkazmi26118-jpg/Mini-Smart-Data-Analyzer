"""
Mini Smart Data Analyzer
Assignment 3 - NumPy + Groq API
"""

import os
import numpy as np
from dotenv import load_dotenv
from groq import Groq


def get_user_data():
    """Read and validate at least 10 numerical values from the user."""
    while True:
        raw_data = input(
            "\nEnter at least 10 numbers separated by spaces or commas:\n> "
        ).replace(",", " ").split()

        if len(raw_data) < 10:
            print("Please enter at least 10 values.")
            continue

        try:
            numbers_list = [float(value) for value in raw_data]
            return numbers_list
        except ValueError:
            print("Invalid input. Please enter numbers only (example: 10 20 30).")


def analyze_data(numbers_list):
    """Convert the list to a NumPy array and calculate statistics."""
    data_array = np.array(numbers_list, dtype=float)

    statistics = {
        "mean": np.mean(data_array),
        "median": np.median(data_array),
        "maximum": np.max(data_array),
        "minimum": np.min(data_array),
        "sum": np.sum(data_array),
    }

    sorted_data = np.sort(data_array)
    above_mean = data_array[data_array > statistics["mean"]]

    return data_array, statistics, sorted_data, above_mean


def get_ai_insight(statistics):
    """Send calculated statistics to Groq and return a simple-English insight."""
    load_dotenv()
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key or api_key == "your_groq_api_key_here":
        return (
            "AI insight is unavailable because GROQ_API_KEY is not set. "
            "Add your key to the .env file and run the program again."
        )

    prompt = f"""
You are a friendly data analysis assistant.
Explain these numerical statistics in simple English in 3 to 4 short sentences.
Mention what the mean and median suggest, and briefly describe the range
between the minimum and maximum. Do not invent information.

Mean: {statistics['mean']:.2f}
Median: {statistics['median']:.2f}
Maximum: {statistics['maximum']:.2f}
Minimum: {statistics['minimum']:.2f}
Sum: {statistics['sum']:.2f}
"""

    try:
        client = Groq(api_key=api_key)
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": "You explain numerical data clearly and accurately."
                },
                {"role": "user", "content": prompt},
            ],
            temperature=0.4,
            max_completion_tokens=250,
        )
        return response.choices[0].message.content.strip()
    except Exception as error:
        return (
            "Could not get an AI response. Please check your internet connection, "
            "API key, Groq account limits, and model availability.\n"
            f"Technical detail: {error}"
        )


def display_results(data_array, statistics, sorted_data, above_mean):
    """Display the input data and all required analysis results."""
    print("\n" + "=" * 55)
    print("             MINI SMART DATA ANALYZER")
    print("=" * 55)

    print("\nEntered Data (NumPy Array):")
    print(data_array)

    print("\nSTATISTICS")
    print("-" * 55)
    print(f"Mean    : {statistics['mean']:.2f}")
    print(f"Median  : {statistics['median']:.2f}")
    print(f"Maximum : {statistics['maximum']:.2f}")
    print(f"Minimum : {statistics['minimum']:.2f}")
    print(f"Sum     : {statistics['sum']:.2f}")

    print("\nData in Ascending Order:")
    print(sorted_data)

    print("\nValues Greater Than the Mean:")
    if above_mean.size > 0:
        print(above_mean)
    else:
        print("No values are greater than the mean.")

    print("\nGROQ AI INSIGHT")
    print("-" * 55)
    print(get_ai_insight(statistics))
    print("\n" + "=" * 55)
    print("Analysis completed.")


def main():
    """Run the complete program."""
    print("=" * 55)
    print("             MINI SMART DATA ANALYZER")
    print("=" * 55)
    numbers_list = get_user_data()
    data_array, statistics, sorted_data, above_mean = analyze_data(numbers_list)
    display_results(data_array, statistics, sorted_data, above_mean)


if __name__ == "__main__":
    main()
