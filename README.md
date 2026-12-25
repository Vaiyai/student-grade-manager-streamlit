# 🎓 Student Grade Manager – Streamlit

An interactive and colorful web-based Student Grade Management application built using Python, Streamlit, and Altair.

This project extends a traditional Python CLI-based Student Grade Manager into a modern web application with interactive data visualization, input validation, session management, and class performance analytics.

**Week 1 – Day 4 | Social Eagle – Gen AI Learning Journey**

## 🚀 Features

- Interactive and colorful web dashboard
- Add students with marks between 0 and 100
- Automatic grade calculation
- Student name and mark validation
- Case-insensitive duplicate student detection
- Student record management using Streamlit Session State
- Color-coded student results table
- Interactive student performance chart
- Real-time class statistics
- Clear all student records with confirmation
- Expandable grading scale
- Consistent grade colors across the dashboard

## 📸 Application Screenshot

![Student Grade Manager Dashboard](screenshot.png)

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application and business logic |
| Streamlit | Interactive web application |
| Altair | Data visualization |
| HTML | Custom table rendering |
| CSS | Dashboard styling |
| Git | Version control |
| GitHub | Source code repository |

## 📚 Grading System

| Marks | Grade | Color |
|---|---|---|
| 90–100 | A | 🟢 Green |
| 80–89 | B | 🔵 Blue |
| 70–79 | C | 🟡 Yellow |
| 60–69 | D | 🟠 Orange |
| 0–59 | E | 🔴 Red |

## 📊 Class Statistics

The application automatically calculates and displays:

- Total number of students
- Average marks
- Highest mark
- Lowest mark
- Individual student performance

## ⚙️ Application Workflow

```mermaid
flowchart TD
    A[Launch Streamlit Application] --> B[Enter Student Name and Mark]
    B --> C{Validate Input}
    C -->|Invalid| D[Display Error Message]
    C -->|Valid| E{Duplicate Student?}
    E -->|Yes| F[Reject Duplicate Entry]
    E -->|No| G[Calculate Grade]
    G --> H[Store in Session State]
    H --> I[Update Student Results]
    H --> J[Update Class Statistics]
    H --> K[Update Performance Chart]
    D --> B
    F --> B
```

## 📂 Project Structure

```text
W1D4-St-Student-grade/
├── grade_app.py
├── requirements.txt
├── README.md
├── .gitignore
└── screenshot.png
```

## 💻 Installation and Setup

### 1. Create a virtual environment

```bash
python -m venv venv
```

### 2. Activate the virtual environment

Windows Command Prompt:

```cmd
venv\Scripts\activate
```

Linux or macOS:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run grade_app.py
```

### 5. Access the application

Open the following URL in your browser:

http://localhost:8501

## 🧠 Key Learning Outcomes

Through this project, I gained practical experience in:

- Converting a Python CLI application into a web application
- Streamlit widgets and forms
- Streamlit execution and rerun behavior
- Session state management
- Python functions, lists, and dictionaries
- Input validation and exception prevention
- Duplicate record detection
- String normalization using casefold()
- HTML and CSS customization
- Interactive data visualization using Altair
- Handling deprecated library parameters
- Application debugging and functional testing
- Git and GitHub version control

## 🧪 Application Testing

The application was tested for:

- Valid student entries
- Duplicate student names
- Case-insensitive duplicate detection
- Empty and invalid student names
- Grade calculation
- Class statistics calculation
- Consistent grade colors
- Student record deletion and confirmation
- Dashboard rendering

## ⚠️ Current Limitations

- Student records are stored in Streamlit Session State and are not permanently saved.
- Student names are treated as unique identifiers.
- Records may be lost when the browser session or application server is restarted.

## 🔮 Future Enhancements

- MongoDB database integration
- Unique student ID management
- Edit existing student records
- Delete individual student records
- Search and filter functionality
- CSV and Excel export
- User authentication
- Multiple subject management

## 👨‍💻 Author

**Renganathan Perumal**

Cisco Certified Internetwork Expert – Data Center

CCIE #66839

Network Engineer | Python Automation | AI Learning Enthusiast

## 🙏 Acknowledgements

Developed as part of the Social Eagle Gen AI learning journey.

Built with Python, Streamlit, Altair, and a passion for continuous learning.