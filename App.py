
import streamlit as st
import pandas as pd
from data_store import load_books, add_book, update_book, delete_book

st.title("Book Reading Log")
st.caption("Python + Streamlit + JSON | Create, Read, Update & Delete")

# Add Book
st.header("Add Book")

with st.form("add_form"):
    title = st.text_input("Book Title")
    genre = st.text_input("Genre")
    rating = st.number_input("Rating", 1, 5, 5)

    submitted = st.form_submit_button("Save Book")

    if submitted:
        if not title.strip() or not genre.strip():
            st.error("Please fill in all information.")
        else:
            add_book(title.strip(), genre.strip(), int(rating))
            st.success("Book added successfully!")
            st.rerun()

# Book Records
st.header("Book Records")

books = load_books()

st.metric("Total Books", len(books))

if books:
    st.dataframe(pd.DataFrame(books), use_container_width=True)
else:
    st.info("No books found.")

# Update Book
st.header("Update Book")

if books:
    book_ids = [book["id"] for book in books]

    selected_id = st.selectbox(
        "Select Book ID to Update",
        book_ids,
        format_func=lambda x: f"ID {x} - {next(b['title'] for b in books if b['id'] == x)}"
    )

    selected_book = next(b for b in books if b["id"] == selected_id)

    st.write(
        f"Current Data: {selected_book['title']} | "
        f"{selected_book['genre']} | Rating: {selected_book['rating']}"
    )

    with st.form("update_form"):
        new_title = st.text_input(
            "Book Title",
            value=selected_book["title"]
        )

        new_genre = st.text_input(
            "Genre",
            value=selected_book["genre"]
        )

        new_rating = st.number_input(
            "Rating (1-5)",
            min_value=1,
            max_value=5,
            value=max(1, min(5, int(selected_book["rating"])))
        )

        update_button = st.form_submit_button("Update Book")

        if update_button:
            if not new_title.strip() or not new_genre.strip():
                st.error("Book Title and Genre cannot be empty.")
            elif update_book(
                selected_id,
                new_title.strip(),
                new_genre.strip(),
                int(new_rating)
            ):
                st.success("Book updated successfully!")
                st.rerun()
            else:
                st.error("Book not found.")

# Delete Book
st.header("Delete Book")

if books:
    delete_id = st.selectbox(
        "Select Book ID to Delete",
        [book["id"] for book in books],
        format_func=lambda x: f"ID {x} - {next(b['title'] for b in books if b['id'] == x)}",
        key="delete_id"
    )

    delete_book_data = next(b for b in books if b["id"] == delete_id)

    st.warning(
        f"Selected Book to Delete: {delete_book_data['title']} "
        f"(ID: {delete_id})"
    )

    confirm = st.checkbox(
        f"I confirm that I want to permanently delete '{delete_book_data['title']}'"
    )

    if st.button("Delete Book", type="primary", disabled=not confirm):
        if delete_book(delete_id):
            st.success("Book deleted successfully!")
            st.rerun()
        else:
            st.error("Book not found.")
else:
    st.info("No books available to delete.")
