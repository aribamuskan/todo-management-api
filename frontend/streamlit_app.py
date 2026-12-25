import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import html
from datetime import date
import streamlit as st
from backend.app.schemas.todo import TodoCreate, TodoUpdate
from backend.app.services.todo_service import (
    create_todo,
    get_all_todos,
    update_todo,
    delete_todo,
)

st.set_page_config(
    page_title="TaskFlow | Workspace",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

    .stApp {
        background:
            radial-gradient(ellipse at 10% 0%, #202052 0%, transparent 35%),
            radial-gradient(ellipse at 90% 15%, #142c4c 0%, transparent 30%),
            #090d19;
        color: #f1f5f9;
        font-family: 'DM Sans', sans-serif;
    }
    .block-container { max-width: 1450px; padding: 2.2rem 3rem; }
    header[data-testid="stHeader"] { background: transparent; }
    section[data-testid="stSidebar"] {
        background: #0d1425;
        border-right: 1px solid #26314b;
    }
    .brand { font-size: 27px; font-weight: 800; letter-spacing: -1px; color: #fff; }
    .brand span { color: #a78bfa; }
    .eyebrow {
        color: #9b9bbd; font-size: 11px; letter-spacing: 2px;
        font-weight: 700; margin-top: 5px;
    }
    .hero {
        padding: 27px 30px; border-radius: 22px;
        border: 1px solid #35335f;
        background: linear-gradient(115deg, #282354, #17284a 65%, #17243c);
        margin-bottom: 25px;
    }
    .hero-title { color: #fff; font-size: 32px; font-weight: 800; letter-spacing: -1px; }
    .hero-subtitle { color: #c4c4e3; font-size: 14px; margin-top: 7px; }
    .section-heading {
        font-size: 21px; font-weight: 800; color: #f8fafc;
        margin: 24px 0 15px;
    }
    .metric {
        padding: 21px; min-height: 140px; border-radius: 18px;
        border: 1px solid #303b59;
        background: linear-gradient(145deg, #19233c, #111a2d);
    }
    .metric-top {
        display: flex; justify-content: space-between;
        color: #aab6cf; font-size: 13px; font-weight: 600;
    }
    .metric-number { color: #fff; font-size: 34px; font-weight: 800; margin-top: 16px; }
    .metric-note { color: #929db5; font-size: 12px; margin-top: 3px; }
    .task-card {
        border: 1px solid #2b3650;
        background: linear-gradient(145deg, #172239, #111a2b);
        border-radius: 16px; padding: 19px; margin: 7px 0;
    }
    .task-name { font-size: 17px; color: #f8fafc; font-weight: 700; }
    .task-desc { font-size: 13px; color: #a5b1c8; margin-top: 7px; }
    .task-status { font-size: 11px; font-weight: 700; margin-top: 12px; }
    .completed { color: #6ee7b7; }
    .pending { color: #fbbf24; }
    div[data-testid="stForm"] {
        border: 1px solid #303b59; background: #131d31;
        padding: 22px; border-radius: 18px;
    }
    div.stButton > button, div.stFormSubmitButton > button {
        border-radius: 10px; font-weight: 700; min-height: 40px;
        border: 1px solid #5545a3;
        background: linear-gradient(110deg, #7256dc, #5266d9);
        color: white;
    }
    div.stButton > button:hover, div.stFormSubmitButton > button:hover {
        border-color: #a78bfa; color: white; filter: brightness(1.12);
    }
    div[data-baseweb="input"] input, div[data-baseweb="textarea"] textarea {
        background: #0e1729;
    }
    div[data-testid="stProgressBar"] > div > div {
        background: linear-gradient(90deg, #8b5cf6, #38bdf8);
    }
    .stTabs [data-baseweb="tab"] { color: #aab6cf; font-weight: 700; }
    .stTabs [aria-selected="true"] { color: #c4b5fd !important; }
    hr { border-color: #293650; }
    footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown('<div class="brand">✦ Task<span>Flow</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="eyebrow">YOUR PRODUCTIVITY SPACE</div>', unsafe_allow_html=True)
    st.divider()

    page = st.radio(
        "WORKSPACE",
        ["Dashboard", "All Tasks", "Pending Tasks", "Completed Tasks"],
    )

    st.divider()
    st.markdown("### ✨ Your Workspace")
    st.caption("Personal productivity hub")
    st.markdown("---")
    st.caption("TASKFLOW  •  VERSION 1.0")

# ---------------- DATABASE READ ----------------

try:
    todos = get_all_todos()
except Exception as error:
    st.error(f"Could not load tasks from the database: {error}")
    st.stop()

completed = [todo for todo in todos if todo.completed]
pending = [todo for todo in todos if not todo.completed]

total_count = len(todos)
completed_count = len(completed)
pending_count = len(pending)
progress = completed_count / total_count if total_count else 0

# ---------------- HERO ----------------

st.markdown(
    """
    <div class="hero">
        <div class="hero-title">Your space. Your progress. ✨</div>
        <div class="hero-subtitle">
            Plan smarter, stay focused and make every day productive.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------- STATISTICS ----------------

st.markdown('<div class="section-heading">Your Overview</div>', unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)
metrics = [
    (c1, "TOTAL TASKS", total_count, "📋", "All your tasks"),
    (c2, "COMPLETED", completed_count, "✓", "Successfully finished"),
    (c3, "PENDING", pending_count, "◷", "Still in progress"),
    (c4, "COMPLETION", f"{progress * 100:.0f}%", "✦", "Overall progress"),
]

for col, label, value, symbol, note in metrics:
    with col:
        st.markdown(
            f"""
            <div class="metric">
                <div class="metric-top"><span>{label}</span><span>{symbol}</span></div>
                <div class="metric-number">{value}</div>
                <div class="metric-note">{note}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown('<div class="section-heading">Your Productivity</div>', unsafe_allow_html=True)
pc1, pc2 = st.columns([4, 1])
with pc1:
    st.progress(progress)
with pc2:
    st.markdown(f"**{progress * 100:.0f}% complete**")

# ---------------- CREATE TASK ----------------

st.markdown('<div class="section-heading">＋ Create a New Task</div>', unsafe_allow_html=True)

with st.form("create_task", clear_on_submit=True):
    title = st.text_input("Task name", placeholder="What would you like to accomplish?")
    description = st.text_area("Task description", placeholder="Add a few details about your task...")

    create_col1, create_col2 = st.columns(2)
    with create_col1:
        priority = st.selectbox("Priority", ["Low", "Medium", "High"], index=1)
    with create_col2:
        has_due_date = st.checkbox("Set a due date")

    due_date = st.date_input("Due date", value=date.today(), disabled=not has_due_date)
    submitted = st.form_submit_button("＋ Create Task", use_container_width=True)

    if submitted:
        if len(title.strip()) < 3:
            st.error("Task title must have at least 3 characters.")
        elif len(title.strip()) > 100:
            st.error("Task title cannot exceed 100 characters.")
        elif len(description.strip()) > 300:
            st.error("Description cannot exceed 300 characters.")
        else:
            try:
                create_todo(
                    TodoCreate(
                        title=title.strip(),
                        description=description.strip() or None,
                        completed=False,
                        priority=priority,
                        due_date=due_date if has_due_date else None,
                    )
                )
                st.success("Your task has been created!")
                st.rerun()
            except Exception as error:
                st.error(f"Could not create task: {error}")

# ---------------- TASK LIST ----------------

st.markdown('<div class="section-heading">Your Tasks</div>', unsafe_allow_html=True)

search = st.text_input("Search tasks", placeholder="🔍 Search by task title...")
filter_option = st.selectbox("Filter tasks", ["All", "Pending", "Completed"])

if page == "Pending Tasks":
    filter_option = "Pending"
elif page == "Completed Tasks":
    filter_option = "Completed"

filtered = todos

if filter_option == "Pending":
    filtered = [todo for todo in filtered if not todo.completed]
elif filter_option == "Completed":
    filtered = [todo for todo in filtered if todo.completed]

if search.strip():
    query = search.strip().casefold()
    filtered = [
        todo for todo in filtered
        if query in todo.title.casefold()
        or query in (todo.description or "").casefold()
    ]

if page == "Dashboard":
    pass

if not filtered:
    st.info("No tasks found. Add a new task to get started! ✨")
else:
    for todo in filtered:
        safe_title = html.escape(todo.title)
        safe_description = html.escape(todo.description or "No description provided.")
        status_class = "completed" if todo.completed else "pending"
        status_text = "✓ COMPLETED" if todo.completed else "◷ PENDING"
        due_text = todo.due_date.strftime("%d %b %Y") if todo.due_date else "No due date"

        with st.container():
            st.markdown(
                f"""
                <div class="task-card">
                    <div class="task-name">{safe_title}</div>
                    <div class="task-desc">{safe_description}</div>
                    <div class="task-desc">
                        Priority: {html.escape(todo.priority)} &nbsp; • &nbsp; Due: {due_text}
                    </div>
                    <div class="task-status {status_class}">{status_text}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            action1, action2, action3 = st.columns([1, 1, 5])

            with action1:
                new_status = not todo.completed
                button_label = "↩ Reopen" if todo.completed else "✓ Complete"
                if st.button(button_label, key=f"status_{todo.id}"):
                    try:
                        update_todo(todo.id, TodoUpdate(completed=new_status))
                        st.rerun()
                    except Exception as error:
                        st.error(f"Could not update task status: {error}")

            with action2:
                if st.button("Delete", key=f"delete_{todo.id}"):
                    try:
                        if delete_todo(todo.id):
                            st.success("Task deleted.")
                        else:
                            st.warning("Task was not found.")
                        st.rerun()
                    except Exception as error:
                        st.error(f"Could not delete task: {error}")

            with st.expander(f"Edit task #{todo.id}"):
                with st.form(f"edit_task_{todo.id}"):
                    edited_title = st.text_input("Task name", value=todo.title, key=f"title_{todo.id}")
                    edited_description = st.text_area(
                        "Task description",
                        value=todo.description or "",
                        key=f"description_{todo.id}",
                    )
                    edit_col1, edit_col2 = st.columns(2)
                    with edit_col1:
                        priority_options = ["Low", "Medium", "High"]
                        current_priority_index = (
                            priority_options.index(todo.priority)
                            if todo.priority in priority_options else 1
                        )
                        edited_priority = st.selectbox(
                            "Priority",
                            priority_options,
                            index=current_priority_index,
                            key=f"priority_{todo.id}",
                        )
                    with edit_col2:
                        has_edited_due_date = st.checkbox(
                            "Set a due date",
                            value=todo.due_date is not None,
                            key=f"has_due_{todo.id}",
                        )

                    edited_due_date = st.date_input(
                        "Due date",
                        value=todo.due_date or date.today(),
                        disabled=not has_edited_due_date,
                        key=f"due_{todo.id}",
                    )
                    save_changes = st.form_submit_button("Save Changes", use_container_width=True)

                    if save_changes:
                        if len(edited_title.strip()) < 3:
                            st.error("Task title must have at least 3 characters.")
                        elif len(edited_title.strip()) > 100:
                            st.error("Task title cannot exceed 100 characters.")
                        elif len(edited_description.strip()) > 300:
                            st.error("Description cannot exceed 300 characters.")
                        else:
                            try:
                                update_todo(
                                    todo.id,
                                    TodoUpdate(
                                        title=edited_title.strip(),
                                        description=edited_description.strip() or None,
                                        priority=edited_priority,
                                        due_date=edited_due_date if has_edited_due_date else None,
                                    ),
                                )
                                st.success("Task updated successfully!")
                                st.rerun()
                            except Exception as error:
                                st.error(f"Could not update task: {error}")

# ---------------- FOOTER ----------------

st.divider()
st.markdown(
    "<center style='color:#75819b;font-size:12px;'>"
    "✦ TASKFLOW &nbsp; • &nbsp; BUILT FOR BETTER PRODUCTIVITY"
    "</center>",
    unsafe_allow_html=True,
)
import sys
from pathlib import Path

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))