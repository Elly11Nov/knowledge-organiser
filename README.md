# Knowledge Organiser

A simple AI-powered personal knowledge organiser built with Python and Streamlit.

## Overview

Knowledge Organiser allows users to capture, organise, search and summarise personal notes in one place.

The application is designed as a learning project to practise building and deploying an AI-powered web application using Python, Streamlit, Gemini and GitHub.

## Features

- **Create notes:** Add notes with a title, category and content.
- **Organise notes:** Group notes into Work, Ideas, Learning and Personal categories.
- **Search notes:** Find notes by title or content.
- **View notes:** Browse notes using card or list layouts.
- **AI summaries:** Generate summaries of individual notes using Gemini.
- **Delete notes:** Remove notes when they are no longer needed.
- **Local storage:** Save notes in the browser using local storage.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | User interface |
| Google Gemini API | AI-powered note summarisation |
| GitHub | Source code repository |
| Streamlit Community Cloud | Application deployment |

## Project Structure

```text
knowledge-organiser/
│
├── app.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository.
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

3. Configure the Gemini API key using Streamlit secrets.
4. Run the application:

```bash
streamlit run app.py
```

## Deployment

The application can be deployed using Streamlit Community Cloud by connecting the GitHub repository and selecting `app.py` as the main application file.

## Learning Objectives

This project explores:

- Building interactive applications with Streamlit.
- Integrating an AI model through an API.
- Managing Python dependencies.
- Using GitHub for source control.
- Deploying applications to the cloud.

## Future Enhancements

- Editing existing notes.
- Exporting notes.
- Persistent database storage.
- User authentication.
- Additional AI-powered organisation features.

---

**Project:** Knowledge Organiser  
**Status:** Learning project
