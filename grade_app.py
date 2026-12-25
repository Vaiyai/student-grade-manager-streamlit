
import streamlit as st
import altair as alt
from html import escape


# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="🎓",
    layout="wide"
)


# --------------------------------------------------
# Grade Color Mapping
# --------------------------------------------------

GRADE_COLORS = {
    "A": "#22c55e",
    "B": "#3b82f6",
    "C": "#eab308",
    "D": "#f97316",
    "E": "#ef4444"
}


# --------------------------------------------------
# Custom CSS Styling
# --------------------------------------------------

st.html("""
<style>

.stApp {
    background: linear-gradient(
        135deg, #eef2ff, #e0f2fe, #f0fdf4
    );
    color: #1e293b;
}

[data-testid="stHeader"] {
    background: transparent;
}

h1, h2, h3 {
    color: #4338ca !important;
}

.stApp label p {
    color: #334155 !important;
}

/* Application Header */

.header {
    background: linear-gradient(
        90deg, #4338ca, #2563eb, #0891b2
    );
    padding: 30px;
    border-radius: 15px;
    color: white;
    margin-bottom: 25px;
}

.header h1 {
    color: white !important;
    margin: 0;
}

.header p {
    color: #e0e7ff;
    font-size: 18px;
}

/* Student Input Form */

[data-testid="stForm"] {
    background-color: white;
    padding: 25px;
    border-radius: 15px;
    border: 1px solid #c7d2fe;
    box-shadow: 0 4px 12px #00000010;
}

[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input {
    background-color: #f8fafc !important;
    color: #1e293b !important;
}

[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(
        90deg, #4338ca, #2563eb
    );
    color: white;
    border: none;
    border-radius: 10px;
    width: 100%;
    font-weight: bold;
}

[data-testid="stFormSubmitButton"] button:hover {
    background: #3730a3;
    color: white;
}

/* Statistics Cards */

[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 15px;
    border-left: 5px solid #6366f1;
    box-shadow: 0 4px 12px #00000010;
}

[data-testid="stMetricValue"] {
    color: #4338ca !important;
}

[data-testid="stMetricLabel"] p {
    color: #334155 !important;
}

/* Student Results Table */

.results-table {
    width: 100%;
    border-collapse: collapse;
    background-color: white;
    border-radius: 12px;
    overflow: hidden;
    box-shadow: 0 4px 12px #00000010;
}

.results-table th {
    background-color: #4338ca !important;
    color: white !important;
    padding: 14px;
    text-align: left;
}

.results-table td {
    color: #1e293b !important;
    padding: 14px;
    border-bottom: 1px solid #e2e8f0;
}

.results-table tr:nth-child(even) {
    background-color: #eef2ff;
}

.results-table tr:nth-child(odd) {
    background-color: #ffffff;
}

/* Grade Labels */

.grade-label {
    display: inline-block;
    min-width: 35px;
    padding: 6px 12px;
    border-radius: 8px;
    color: #111827 !important;
    font-weight: bold;
    text-align: center;
}

/* Grading Scale */

[data-testid="stExpander"] {
    background-color: white;
    border-radius: 12px;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {
    color: #334155 !important;
}

/* Footer */

.footer {
    text-align: center;
    color: #64748b;
    padding: 25px;
}

/* Standard button styling */

[data-testid="stButton"] button {
    background-color: #ffffff !important;
    color: #4338ca !important;
    border: 1px solid #4338ca !important;
    border-radius: 8px;
    font-weight: bold;
}

[data-testid="stButton"] button p {
    color: #4338ca !important;
}

[data-testid="stButton"] button:hover {
    background-color: #eef2ff !important;
}

</style>
""")


# --------------------------------------------------
# Initialize Session State
# --------------------------------------------------

if "students" not in st.session_state:
    st.session_state.students = []

if "confirm_clear" not in st.session_state:
    st.session_state.confirm_clear = False


# --------------------------------------------------
# Function to Calculate Grade
# --------------------------------------------------

def get_grade(mark):

    if mark >= 90:
        return "A"

    elif mark >= 80:
        return "B"

    elif mark >= 70:
        return "C"

    elif mark >= 60:
        return "D"

    else:
        return "E"


# --------------------------------------------------
# Function to Normalize Student Name
# --------------------------------------------------

def normalize_name(name):

    return " ".join(name.split()).casefold()


# --------------------------------------------------
# Function to Check Duplicate Student
# --------------------------------------------------

def student_exists(name):

    for student in st.session_state.students:

        if normalize_name(student["name"]) == normalize_name(name):

            return True

    return False


# --------------------------------------------------
# Application Header
# --------------------------------------------------

st.html("""
<div class="header">

    <h1>🎓 Student Grade Manager</h1>

    <p>Learn · Track · Achieve</p>

    Academic Performance Dashboard

</div>
""")


# --------------------------------------------------
# Student Input Form
# --------------------------------------------------

st.subheader("📝 Add New Student")

with st.form("add_student"):

    col1, col2 = st.columns(2)

    with col1:

        name = st.text_input(
            "Student Name",
            placeholder="Enter student name"
        )

    with col2:

        mark = st.number_input(
            "Student Mark (0 - 100)",
            min_value=0,
            max_value=100,
            step=1
        )

    submitted = st.form_submit_button(
        "➕ Add Student"
    )

    if submitted:

        # Remove unnecessary spaces
        name = " ".join(name.split())

        # Validate empty student name
        if not name:

            st.error(
                "Student name cannot be empty."
            )

        # Validate student name characters
        elif not name.replace(" ", "").isalpha():

            st.error(
                "Student name must contain only letters and spaces."
            )

        # Validate duplicate student
        elif student_exists(name):

            st.error(
                f"Student {name} already exists! "
                "Duplicate entries are not allowed."
            )

        # Add valid student
        else:

            grade = get_grade(mark)

            student = {
                "name": name,
                "mark": mark,
                "grade": grade
            }

            st.session_state.students.append(student)

            st.success(
                f"Student {name} added successfully!"
            )


# --------------------------------------------------
# Clear All Students
# --------------------------------------------------

if st.session_state.students:

    if st.button("🗑️ Clear All Students"):

        st.session_state.confirm_clear = True

    if st.session_state.confirm_clear:

        st.warning(
            "Are you sure you want to delete all student records?"
        )

        confirm_col, cancel_col = st.columns(2)

        with confirm_col:

            if st.button(
                "Yes, Delete All",
                type="primary"
            ):

                st.session_state.students.clear()

                st.session_state.confirm_clear = False

                st.rerun()

        with cancel_col:

            if st.button("Cancel"):

                st.session_state.confirm_clear = False

                st.rerun()


# --------------------------------------------------
# Display Results and Class Statistics
# --------------------------------------------------

if st.session_state.students:

    marks = []

    for student in st.session_state.students:

        marks.append(student["mark"])

    # Calculate statistics

    average = sum(marks) / len(marks)

    highest = max(marks)

    lowest = min(marks)

    total_students = len(st.session_state.students)


    # --------------------------------------------------
    # Class Statistics
    # --------------------------------------------------

    st.subheader("📊 Class Statistics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "👥 Total Students",
        total_students
    )

    col2.metric(
        "📈 Class Average",
        f"{average:.1f}"
    )

    col3.metric(
        "🏆 Highest Mark",
        highest
    )

    col4.metric(
        "📉 Lowest Mark",
        lowest
    )

    st.divider()


    # --------------------------------------------------
    # Student Results and Performance Chart
    # --------------------------------------------------

    left, right = st.columns(2)


    # --------------------------------------------------
    # Student Results Table
    # --------------------------------------------------

    with left:

        st.subheader("📋 Student Results")

        table_html = """
        <table class="results-table">

            <thead>
                <tr>
                    <th>Name</th>
                    <th>Mark</th>
                    <th>Grade</th>
                </tr>
            </thead>

            <tbody>
        """

        for student in st.session_state.students:

            grade = student["grade"]

            color = GRADE_COLORS[grade]

            safe_name = escape(student["name"])

            table_html += f"""
            <tr>

                <td>{safe_name}</td>

                <td>{student['mark']}</td>

                <td>
                    <span class="grade-label"
                          style="background-color: {color};">
                        {grade}
                    </span>
                </td>

            </tr>
            """

        table_html += """
            </tbody>
        </table>
        """

        # Render HTML directly
        st.html(table_html)


    # --------------------------------------------------
    # Student Performance Chart
    # --------------------------------------------------

    with right:

        st.subheader("📊 Student Performance")

        chart = alt.Chart(
            alt.Data(
                values=st.session_state.students
            )
        ).mark_bar(

            cornerRadiusEnd=5,

            size=25

        ).encode(

            x=alt.X(
                "mark:Q",
                title="Marks",
                scale=alt.Scale(domain=[0, 100])
            ),

            y=alt.Y(
                "name:N",
                title="Student Name",
                sort=None
            ),

            color=alt.Color(
                "grade:N",
                title="Grade",

                scale=alt.Scale(
                    domain=list(GRADE_COLORS.keys()),
                    range=list(GRADE_COLORS.values())
                ),

                legend=alt.Legend(
                    orient="bottom"
                )
            ),

            tooltip=[

                alt.Tooltip(
                    "name:N",
                    title="Student"
                ),

                alt.Tooltip(
                    "mark:Q",
                    title="Mark"
                ),

                alt.Tooltip(
                    "grade:N",
                    title="Grade"
                )
            ]

        ).properties(

            height=max(250, total_students * 40),

            background="#ffffff"

        ).configure_axis(

            labelColor="#334155",

            titleColor="#334155",

            gridColor="#e2e8f0",

            domainColor="#cbd5e1"

        ).configure_legend(

            labelColor="#334155",

            titleColor="#334155"

        ).configure_view(

            strokeWidth=0

        )

        st.altair_chart(
            chart,
            width="stretch",
            theme=None
        )

    st.divider()


else:

    st.info(
        "No students added yet. Add your first student!"
    )


# --------------------------------------------------
# Grading Scale
# --------------------------------------------------

with st.expander("📚 View Grading Scale"):

    grading_scale = {

        "A": "90 - 100",

        "B": "80 - 89",

        "C": "70 - 79",

        "D": "60 - 69",

        "E": "0 - 59"
    }

    scale_html = """
    <table class="results-table">

        <thead>
            <tr>
                <th>Marks</th>
                <th>Grade</th>
            </tr>
        </thead>

        <tbody>
    """

    for grade, mark_range in grading_scale.items():

        color = GRADE_COLORS[grade]

        scale_html += f"""
        <tr>

            <td>{mark_range}</td>

            <td>
                <span class="grade-label"
                      style="background-color: {color};">
                    {grade}
                </span>
            </td>

        </tr>
        """

    scale_html += """
        </tbody>
    </table>
    """

    # Render HTML directly
    st.html(scale_html)


# --------------------------------------------------
# Application Footer
# --------------------------------------------------

st.html("""
<div class="footer">

    🎓 Student Grade Manager<br>

    Built with Python & Streamlit<br>

    Week 1 - Day 4 | Social Eagle

</div>
""")
