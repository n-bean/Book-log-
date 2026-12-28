import sqlite3
import pandas as pd
import streamlit as st

# Configure the application
st.set_page_config(page_title="Book log", page_icon="📚")
st.title("Book log")
st.caption("A personal reading archive")

# Create or open the database
connection = sqlite3.connect("books.db")

connection.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        genre TEXT,
        pages INTEGER,
        date_started TEXT,
        date_finished TEXT,
        rating REAL,
        perspective TEXT,
        review TEXT
    )
""")

connection.commit()

# Book entry form
st.subheader("Add a book")

with st.form("book_form"):
    title = st.text_input("Book title")
    author = st.text_input("Author")

    genre = st.selectbox("Genre", [
        "Literary Fiction",
        "Classic Literature",
        "Historical Fiction",
        "Philosophy",
        "Nonfiction",
        "Biography",
        "Memoir",
        "Sci-fi",
        "Fantasy",
        "Other"
    ])

    pages = st.number_input(
        "Number of pages", min_value=1, step=1
    )

    status = st.selectbox("Reading status", [
        "Completed",
        "Did not finish"
    ])

    date_started = st.date_input("Date started")

    date_finished = st.date_input(
        "Date finished", value=None
    )

    rating = st.slider(
        "Rating out of 10", 0.0, 10.0, 5.0, 0.5
    )

    st.caption(
        "Completion date and rating are only saved for completed books."
    )

    perspective = st.selectbox("Narrative perspective", [
        "First person",
        "Second person",
        "Third person",
        "Multiple perspectives",
        "Not applicable"
    ])

    review = st.text_area("Personal review or reason for DNF")

    submitted = st.form_submit_button("Save book")

    if submitted:
        if not title.strip() or not author.strip():
            st.error("Please enter a title and author.")

        elif status == "Completed" and date_finished is None:
            st.error("Please enter a completion date.")

        elif status == "Completed" and date_finished < date_started:
            st.error("The completion date cannot precede the start date.")

        else:
            saved_date = (
                str(date_finished) if status == "Completed" else None
            )

            saved_rating = (
                rating if status == "Completed" else None
            )

            connection.execute("""
                INSERT INTO books (
                    title, author, genre, pages,
                    date_started, date_finished,
                    rating, perspective, review
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                title.strip(), author.strip(), genre, pages,
                str(date_started), saved_date, saved_rating,
                perspective, review
            ))

            connection.commit()
            st.success("Book successfully added!")

# Retrieve saved records
books = pd.read_sql_query(
    "SELECT * FROM books ORDER BY date_finished DESC, id DESC",
    connection
)

connection.close()

# Reading statistics
st.subheader("Reading statistics")

if not books.empty:

    books["status"] = books["date_finished"].apply(
        lambda date: "Completed" if pd.notna(date) else "Did not finish"
    )

    books["days_to_complete"] = (
        pd.to_datetime(books["date_finished"]) -
        pd.to_datetime(books["date_started"])
    ).dt.days.add(1).astype("Int64")

    completed_books = books[books["status"] == "Completed"]
    unfinished_books = books[books["status"] == "Did not finish"]

    first, second, third, fourth = st.columns(4)

    first.metric("Books completed", len(completed_books))
    second.metric("Did not finish", len(unfinished_books))
    third.metric("Pages in completed books", int(completed_books["pages"].sum()))

    if not completed_books.empty:
        fourth.metric(
            "Average rating",
            round(completed_books["rating"].mean(), 1)
        )

        st.metric(
            "Average days to complete",
            round(completed_books["days_to_complete"].mean(), 1)
        )

        st.subheader("Completed books by genre")
        st.bar_chart(completed_books["genre"].value_counts())

    else:
        fourth.metric("Average rating", "N/A")

    completion_rate = len(completed_books) / len(books) * 100
    st.metric("Completion rate", f"{completion_rate:.1f}%")

    # Completed books
    st.subheader("Completed books")

    if not completed_books.empty:
        st.dataframe(
            completed_books.drop(columns=["id"]),
            hide_index=True
        )
    else:
        st.info("No completed books recorded.")

    # Did not finish section
    st.subheader("Did not finish")

    if not unfinished_books.empty:
        st.dataframe(
            unfinished_books.drop(columns=[
                "id", "date_finished", "rating", "days_to_complete"
            ]),
            hide_index=True
        )
    else:
        st.info("No unfinished books recorded.")

    # Export all reading records
    st.download_button(
        "Export reading log",
        books.to_csv(index=False),
        file_name="reading_log.csv",
        mime="text/csv"
    )

else:
    st.info("Add your first book to begin your reading archive.")
   
