import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Book log",
    page_icon="📚"
)

st.title("Book log")
st.caption("A personal reading archive")

st.info(
    "Public portfolio demonstration. "
    "Sample data is displayed and submissions are disabled."
)

# Preview of the book entry interface
st.subheader("Add a book")

st.text_input("Book title", disabled=True)
st.text_input("Author", disabled=True)

st.selectbox("Genre", [
    "Literary Fiction",
    "Classic Literature",
    "Historical Fiction",
    "Philosophy",
    "Nonfiction",
    "Biography",
    "Memoir",
    "Mystery",
    "Fantasy",
    "Other"
], disabled=True)

st.number_input(
    "Number of pages",
    min_value=1,
    step=1,
    disabled=True
)

st.selectbox("Reading status", [
    "Completed",
    "Did not finish"
], disabled=True)

st.date_input("Date started", disabled=True)

st.date_input(
    "Date finished",
    value=None,
    disabled=True
)

st.slider(
    "Rating out of 10",
    0.0, 10.0, 5.0, 0.5,
    disabled=True
)

st.selectbox("Narrative perspective", [
    "First person",
    "Second person",
    "Third person",
    "Multiple perspectives",
    "Not applicable"
], disabled=True)

st.text_area(
    "Personal review or reason for DNF",
    disabled=True
)

st.button("Save book", disabled=True)

# Illustrative reading records
books = pd.DataFrame([
    ["The Sun Also Rises", "Ernest Hemingway",
     "Classic Literature", 251, 8.0, 12, "Completed"],

    ["The Stranger", "Albert Camus",
     "Philosophy", 123, 9.0, 5, "Completed"],

    ["My Year of Rest and Relaxation", "Ottessa Moshfegh",
     "Literary Fiction", 289, 6.0, 14, "Completed"],

    ["Educated", "Tara Westover",
     "Memoir", 334, 8.5, 10, "Completed"],

    ["Example unfinished book", "Example author",
     "Literary Fiction", 420, None, None, "Did not finish"]
], columns=[
    "Title",
    "Author",
    "Genre",
    "Pages",
    "Rating",
    "Days to complete",
    "Status"
])

# Separate reading records
completed = books[books["Status"] == "Completed"]
unfinished = books[books["Status"] == "Did not finish"]

# Reading analytics
st.subheader("Reading statistics")

first, second, third, fourth = st.columns(4)

first.metric(
    "Books completed",
    len(completed)
)

second.metric(
    "Did not finish",
    len(unfinished)
)

third.metric(
    "Pages in completed books",
    int(completed["Pages"].sum())
)

fourth.metric(
    "Average rating",
    round(completed["Rating"].mean(), 1)
)

st.metric(
    "Average days to complete",
    round(completed["Days to complete"].mean(), 1)
)

completion_rate = len(completed) / len(books) * 100

st.metric(
    "Completion rate",
    f"{completion_rate:.1f}%"
)

st.subheader("Completed books by genre")
st.bar_chart(completed["Genre"].value_counts())

st.subheader("Completed books")
st.dataframe(completed, hide_index=True)

st.subheader("Did not finish")
st.dataframe(
    unfinished.drop(columns=[
        "Rating",
        "Days to complete"
    ]),
    hide_index=True
)

st.download_button(
    "Export sample reading log",
    books.to_csv(index=False),
    file_name="sample_reading_log.csv",
    mime="text/csv"
)
git add demo.py
git commit -m "Add read-only public portfolio demonstration"
git push
