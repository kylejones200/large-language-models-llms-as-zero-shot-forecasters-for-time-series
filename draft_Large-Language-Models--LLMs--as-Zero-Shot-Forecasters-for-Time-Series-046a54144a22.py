# Description: Short example for Large Language Models LLMs as Zero Shot Forecasters for Time Series.


import logging

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from transformers import pipeline


def main():
    np.random.seed(42)

    logger = logging.getLogger(__name__)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )


    # Generate a synthetic time series
    time = pd.date_range(start="2023-01-01", periods=50, freq="D")
    values = 100 + 2 * np.arange(50) + np.random.normal(0, 5, 50)
    # Create a DataFrame
    data = pd.DataFrame({"date": time, "value": values})
    logger.info(data.head())

    # Generate a prompt
    prompt = """
    Given the following time series data:
    Date: 2023-01-01, Value: 100
    Date: 2023-01-02, Value: 102
    Date: 2023-01-03, Value: 104
    Date: 2023-01-04, Value: 106
    Date: 2023-01-05, Value: 108

    Predict the next 5 values in the series.
    """
    logger.info(prompt)


    # Load a pre-trained language model
    llm = pipeline("text-generation", model="gpt-3.5-turbo")
    # Generate a prediction
    response = llm(prompt, max_length=100, num_return_sequences=1)
    logger.info("LLM Forecast:")
    logger.info(response[0]["generated_text"])

    # Example output (manually extracted for demonstration purposes)
    forecast = [110, 112, 114, 116, 118]

    # Add forecasted values to the DataFrame
    future_dates = pd.date_range(
        start=data["date"].iloc[-1] + pd.Timedelta(days=1), periods=len(forecast)
    )
    forecast_df = pd.DataFrame({"date": future_dates, "value": forecast})


    plt.figure(figsize=(10, 6))
    plt.plot(data["date"], data["value"], label="Historical Data")
    plt.plot(
        forecast_df["date"], forecast_df["value"], label="LLM Forecast", linestyle="--"
    )
    plt.title("LLM-Based Time Series Forecast")
    plt.xlabel("Date")
    plt.ylabel("Value")
    plt.legend()
    plt.show()


if __name__ == "__main__":
    main()
