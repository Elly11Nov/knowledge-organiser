import streamlit as st

st.set_page_config(
    page_title="Knowledge Organiser",
    page_icon="📝",
    layout="wide"
)

st.title("📝 Knowledge Organiser")
st.write("Capture, organise and find your knowledge.")

# Initialise notes
if "notes" not in st.session_state:
    st.session_state.notes = []

# Sidebar
st.sidebar.header("Navigation")
page = st.sidebar.radio(
    "Choose a page",
    ["My Notes", "Add Note"]
)

# Add Note page
if page == "Add Note":
    st.header("Create a new note")

    title = st.text_input("Note title")

    category = st.selectbox(
        "Category",
        ["Work", "Ideas", "Learning", "Personal"]
    )

    content = st.text_area("Note content", height=200)

    if st.button("Save note"):
        if title and content:
            st.session_state.notes.append({
                "title": title,
                "category": category,
                "content": content
            })
            st.success("Note saved!")
        else:
            st.warning("Please enter a title and some content.")

# My Notes page
elif page == "My Notes":
    st.header("My Notes")

    search = st.text_input("Search notes")

    filtered_notes = [
        note for note in st.session_state.notes
        if search.lower() in note["title"].lower()
        or search.lower() in note["content"].lower()
    ]

    if not filtered_notes:
        st.info("No notes found. Add your first note!")

    for index, note in enumerate(filtered_notes):
        with st.expander(f"{note['title']} — {note['category']}"):
            st.write(note["content"])

            if st.button("Delete note", key=f"delete_{index}"):
                st.session_state.notes.remove(note)
                st.rerun()

