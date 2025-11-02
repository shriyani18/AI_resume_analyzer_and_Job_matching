# modules/dashboard.py
import pandas as pd
import streamlit as st

def show_dashboard(results: list):
    """
    Display a sortable/filterable table of parsed resumes with ATS scores.
    results should be a list of dictionaries (one per resume).
    """
    if not results:
        st.warning("No results to display.")
        return

    df = pd.DataFrame(results)

    # Optional: choose which columns to show
    st.subheader("Parsed Resumes & ATS Scores")
    st.dataframe(df, use_container_width=True)

    # Download button
    csv = df.to_csv(index=False)
    st.download_button(
        label="Download results as CSV",
        data=csv,
        file_name="parsed_results.csv",
        mime="text/csv"
    )
