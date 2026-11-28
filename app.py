
import streamlit as st


# Page configuration
st.set_page_config(
    page_title="VoiceBuddy",
    page_icon="🎓",
    layout="wide"
)


# VoiceBuddy Demo Mode

def generate_ai_answer(prompt):
    language = "English"

    if "Preferred language: Telugu" in prompt:
        language = "Telugu"
    elif "Preferred language: Hindi" in prompt:
        language = "Hindi"

    topic = "your topic"

    for marker in ["Student question:", "Topic:"]:
        if marker in prompt:
            topic = prompt.split(marker, 1)[1].strip().split("\n")[0]
            break

    if language == "Telugu":
        return f"""
### 🎓 VoiceBuddy సమాధానం

**మీ ప్రశ్న:** {topic}

**సులభమైన వివరణ:**

ఈ అంశాన్ని అర్థం చేసుకోవడానికి ముందుగా దాని ప్రాథమిక భావనలను తెలుసుకోవాలి.

1. ఈ అంశానికి సంబంధించిన ముఖ్యమైన నిర్వచనాన్ని చదవండి.
2. చిన్న చిన్న ఉదాహరణలతో నేర్చుకోండి.
3. ప్రాక్టీస్ చేయడం ద్వారా మీ అవగాహనను పెంచుకోండి.

**ముఖ్యమైన విషయం:** ప్రతి అంశాన్ని ఒక్కొక్క దశగా నేర్చుకుంటే సులభంగా అర్థమవుతుంది.

---
*Demo Mode: ఇది నమూనా సమాధానం. Live AI response కాదు.*
"""

    elif language == "Hindi":
        return f"""
### 🎓 VoiceBuddy उत्तर

**आपका प्रश्न:** {topic}

**आसान व्याख्या:**

इस विषय को समझने के लिए पहले इसकी बुनियादी बातों को जानना जरूरी है।

1. इस विषय की परिभाषा पढ़ें।
2. छोटे उदाहरणों के साथ सीखें।
3. अभ्यास करके अपनी समझ बढ़ाएँ।

**महत्वपूर्ण बात:** हर विषय को धीरे-धीरे सीखना आसान होता है।

---
*Demo Mode: यह एक नमूना उत्तर है, Live AI response नहीं।*
"""

    else:
        return f"""
### 🎓 VoiceBuddy Answer

**Your Question:** {topic}

**Simple Explanation:**

To understand this topic, first learn its basic concepts.

1. Understand the definition of the topic.
2. Learn with simple examples.
3. Practice step by step.
4. Revise the important points.

**Learning Tip:** Try to understand the concept instead of memorizing it.

---
*Demo Mode: This is a sample response, not a live AI-generated answer.*
"""


# App title
st.title("🎓 VoiceBuddy")
st.subheader("Your AI Voice Learning Assistant")
st.sidebar.success("🟢 Demo Mode Active")

st.write(
    "Learn anything, ask questions and understand topics "
    "in your preferred language!"
)

# Sidebar
st.sidebar.title("Student Profile")

level = st.sidebar.selectbox(
    "Select your education level",
    ["School", "Intermediate", "College"]
)

language = st.sidebar.selectbox(
    "Choose your language",
    ["English", "Telugu", "Hindi"]
)

subject = st.sidebar.selectbox(
    "Select your subject",
    ["Mathematics", "Science", "English",
     "Physics", "Chemistry", "Computer Science",
     "Programming", "DBMS", "Other"]
)

st.divider()

# Main learning section
st.header("💬 Ask VoiceBuddy")

question = st.text_area(
    "Enter your academic question:",
    placeholder="Example: Explain Python loops in simple words..."
)

if st.button("Submit Question"):
    if question.strip():
        prompt = f"""
        Student level: {level}
        Subject: {subject}
        Preferred language: {language}

        Student question: {question}

        Explain the answer in the selected language.
        Use simple words, examples and step-by-step explanation.
        """
        with st.spinner("VoiceBuddy is preparing your answer..."):
            answer = generate_ai_answer(prompt)

        if answer:
            st.success("Answer generated!")
            st.subheader("🎓 VoiceBuddy Answer")
            st.markdown(answer)
    else:
        st.warning("Please enter a question.")

st.divider()



# Learning tools
st.header("📚 Learning Tools")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("📝 Study Summary")
    st.write("Generate simple topic summaries.")

with col2:
    st.subheader("❓ Practice Quiz")
    st.write("Practice questions for better learning.")

with col3:
    st.subheader("🔊 Voice Learning")
    st.write("Voice features will be added next.")

st.divider()

st.caption("VoiceBuddy | Learn in your own language ❤️")

# AI Topic Learning Feature

st.divider()
st.header("📚 Topic Learning")

st.write("Enter any topic and learn it in a simple way!")

topic = st.text_input(
    "Enter your topic:",
    placeholder="Example: Python, Java, SQL, Loops, Functions..."
)

if st.button("Learn Topic"):
    if not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        prompt = f"""
        Teach this topic to a student.

        Topic: {topic}
        Education level: {level}
        Subject: {subject}
        Preferred language: {language}

        Explain using these sections:
        1. What is this topic?
        2. Simple explanation
        3. Syntax (if applicable)
        4. Easy code example
        5. Expected output
        6. Real-life example
        7. Important points
        8. Common mistakes students should avoid

        Use beginner-friendly explanations.
        If it is a programming topic, include correct,
        runnable code and explain it step by step.
        Reply in the selected language.
        """

        with st.spinner("Preparing your lesson..."):
            answer = generate_ai_answer(prompt)

        if answer:
            st.success("Your lesson is ready!")
            st.markdown(answer)



# Improved Study Summary Feature

st.divider()
st.header("📝 Smart Study Summary")

st.write("Paste your notes to get a simple summary and important points.")

notes = st.text_area(
    "Enter your study notes:",
    placeholder="Paste your lesson content here..."
)

if st.button("Generate Summary"):
    if notes.strip():

        sentences = [
            sentence.strip()
            for sentence in notes.replace("!", ".").replace("?", ".").split(".")
            if sentence.strip()
        ]

        summary = ". ".join(sentences[:3])

        st.subheader("📖 Short Summary")
        st.write(summary + ".")

        st.subheader("⭐ Important Points")

        for point in sentences:
            st.write("•", point)

        word_count = len(notes.split())

        st.metric("Total Words", word_count)

        download_text = (
            "VoiceBuddy Study Summary\n\n"
            + summary
            + "\n\nImportant Points:\n"
            + "\n".join("- " + point for point in sentences)
        )

        st.download_button(
            "📥 Download Summary",
            download_text,
            file_name="VoiceBuddy_Summary.txt"
        )

        st.success("Summary generated successfully!")

    else:
        st.warning("Please enter your study notes.")

        
# Practice Quiz with Multilingual Explanations

st.divider()
st.header("❓ Practice Quiz")

st.write("Test your Python knowledge and learn from your mistakes!")

quiz_questions = [
    {
        "question": "1. Which keyword is used to define a function in Python?",
        "options": ["A. function", "B. def", "C. fun", "D. define"],
        "answer": "B. def",
        "explanation": {
            "English": "The 'def' keyword is used to create a function in Python. It tells Python that a new function is being created.",
            "Telugu": "Python lo function create cheyadaniki 'def' keyword use chestham. Deeni dwara kotha function ni create chestham.",
            "Hindi": "Python mein function banane ke liye 'def' keyword ka use hota hai. Isse ek naya function create hota hai."
        }
    },
    {
        "question": "2. Which loop is used to repeat a block of code?",
        "options": ["A. if", "B. print", "C. for", "D. input"],
        "answer": "C. for",
        "explanation": {
            "English": "A for loop is used to repeat a block of code for items in a sequence or for a specified range.",
            "Telugu": "Oka task ni multiple times repeat cheyadaniki for loop use chestham. Example: 5 times print cheyali ante for loop use cheyochu.",
            "Hindi": "Kisi kaam ko baar-baar repeat karne ke liye for loop ka use hota hai. Jaise kisi statement ko 5 baar print karna."
        }
    },
    {
        "question": "3. Which symbol is used for comments in Python?",
        "options": ["A. //", "B. #", "C. /*", "D. @"],
        "answer": "B. #",
        "explanation": {
            "English": "The # symbol is used for single-line comments in Python. Comments help explain code and are ignored during execution.",
            "Telugu": "Python lo single-line comments rayadaniki # symbol use chestham. Comments code gurinchi explain chesthayi. Python vatini execute cheyadu.",
            "Hindi": "Python mein single-line comments likhne ke liye # symbol use hota hai. Comments code ko samjhane mein madad karte hain aur execute nahi hote."
        }
    }
]

with st.form("quiz_form"):
    user_answers = []

    for i, q in enumerate(quiz_questions):
        st.write(q["question"])

        answer = st.radio(
            "Choose your answer:",
            q["options"],
            index=None,
            key=f"quiz_{i}"
        )

        user_answers.append(answer)

    submitted = st.form_submit_button("Submit Quiz")

if submitted:
    if any(answer is None for answer in user_answers):
        st.warning("Please answer all questions before submitting.")
    else:
        score = 0

        for i, q in enumerate(quiz_questions):
            if user_answers[i] == q["answer"]:
                score += 1

        st.subheader("📊 Your Quiz Result")
        st.success(f"Your Score: {score}/{len(quiz_questions)}")

        for i, q in enumerate(quiz_questions):
            st.divider()

            if user_answers[i] == q["answer"]:
                st.success(f"Question {i+1}: Correct Answer!")
            else:
                st.error(f"Question {i+1}: Incorrect Answer")

            st.write("Your answer:", user_answers[i])
            st.write("Correct answer:", q["answer"])

            # Show explanation in selected language
            st.info(
                "💡 Explanation: " + q["explanation"][language]
            )

        if score == len(quiz_questions):
            st.balloons()
            st.write("Excellent! All answers are correct!")
        else:
            st.write("Keep practicing! Learn from the explanations and try again.")

# Topic-Based Quiz

st.divider()
st.header("🧠 Topic-Based Quiz")

st.write("Choose a topic and test your knowledge!")

quiz_topic = st.selectbox(
    "Select a topic:",
    ["Python", "SQL", "DBMS", "Data Science", "Mathematics"]
)

difficulty = st.selectbox(
    "Select difficulty:",
    ["Easy", "Medium", "Hard"]
)



topic_quizzes = {
    "Python": {
        "Easy": [
            {"q": "Which keyword defines a function?", "options": ["A. function", "B. def", "C. fun", "D. create"], "answer": "B. def", "explanation": "def is used to define functions."},
            {"q": "Which symbol is used for comments?", "options": ["A. //", "B. #", "C. @", "D. &"], "answer": "B. #", "explanation": "# is used for single-line comments."}
        ],
        "Medium": [
            {"q": "What is 10 // 3?", "options": ["A. 3.33", "B. 3", "C. 1", "D. 10"], "answer": "B. 3", "explanation": "// performs floor division."},
            {"q": "Which data structure stores unique values?", "options": ["A. List", "B. Tuple", "C. Set", "D. String"], "answer": "C. Set", "explanation": "A set stores unique elements."}
        ],
        "Hard": [
            {"q": "What is [x*x for x in range(3)]?", "options": ["A. [1,4,9]", "B. [0,1,4]", "C. [0,1,2]", "D. [1,2,3]"], "answer": "B. [0,1,4]", "explanation": "The values 0, 1, 2 are squared."},
            {"q": "What does lambda create?", "options": ["A. Class", "B. Anonymous function", "C. Loop", "D. Module"], "answer": "B. Anonymous function", "explanation": "Lambda creates an anonymous function."}
        ]
    },

    "SQL": {
        "Easy": [
            {"q": "Which command retrieves data?", "options": ["A. INSERT", "B. SELECT", "C. DELETE", "D. UPDATE"], "answer": "B. SELECT", "explanation": "SELECT retrieves data from a table."},
            {"q": "Which command adds a new record?", "options": ["A. INSERT", "B. SELECT", "C. DROP", "D. ALTER"], "answer": "A. INSERT", "explanation": "INSERT adds new records."}
        ],
        "Medium": [
            {"q": "Which clause filters records?", "options": ["A. ORDER BY", "B. WHERE", "C. GROUP BY", "D. JOIN"], "answer": "B. WHERE", "explanation": "WHERE filters records based on conditions."},
            {"q": "Which function counts rows?", "options": ["A. SUM()", "B. AVG()", "C. COUNT()", "D. MAX()"], "answer": "C. COUNT()", "explanation": "COUNT() returns the number of rows."}
        ],
        "Hard": [
            {"q": "Which JOIN returns only matching rows?", "options": ["A. LEFT JOIN", "B. RIGHT JOIN", "C. INNER JOIN", "D. FULL JOIN"], "answer": "C. INNER JOIN", "explanation": "INNER JOIN returns rows with matching values in both tables."},
            {"q": "Which clause filters grouped results?", "options": ["A. WHERE", "B. HAVING", "C. ORDER BY", "D. DISTINCT"], "answer": "B. HAVING", "explanation": "HAVING filters groups after GROUP BY."}
        ]
    },

    "DBMS": {
        "Easy": [
            {"q": "What is the full form of DBMS?", "options": ["A. Data Backup Management System", "B. Database Management System", "C. Digital Base System", "D. Data Build System"], "answer": "B. Database Management System", "explanation": "DBMS means Database Management System."},
            {"q": "Which key uniquely identifies a record?", "options": ["A. Foreign Key", "B. Primary Key", "C. Duplicate Key", "D. Secondary Key"], "answer": "B. Primary Key", "explanation": "A Primary Key uniquely identifies each row."}
        ],
        "Medium": [
            {"q": "What is normalization used for?", "options": ["A. Increase duplication", "B. Reduce redundancy", "C. Delete database", "D. Create passwords"], "answer": "B. Reduce redundancy", "explanation": "Normalization reduces unnecessary data duplication."},
            {"q": "A foreign key refers to which key?", "options": ["A. Primary Key", "B. Candidate Key only", "C. Duplicate Key", "D. None"], "answer": "A. Primary Key", "explanation": "A foreign key commonly references a primary key in another table."}
        ],
        "Hard": [
            {"q": "Which ACID property ensures all-or-nothing transactions?", "options": ["A. Consistency", "B. Isolation", "C. Atomicity", "D. Durability"], "answer": "C. Atomicity", "explanation": "Atomicity ensures a transaction completes fully or not at all."},
            {"q": "Which normal form removes transitive dependencies?", "options": ["A. 1NF", "B. 2NF", "C. 3NF", "D. 4NF"], "answer": "C. 3NF", "explanation": "Third Normal Form removes transitive dependencies of non-key attributes."}
        ]
    },

    "Data Science": {
        "Easy": [
            {"q": "Which language is widely used in Data Science?", "options": ["A. Python", "B. HTML", "C. CSS", "D. XML"], "answer": "A. Python", "explanation": "Python is widely used in Data Science."},
            {"q": "What is data?", "options": ["A. Raw facts", "B. A keyboard", "C. A monitor", "D. A browser"], "answer": "A. Raw facts", "explanation": "Data consists of raw facts and information."}
        ],
        "Medium": [
            {"q": "Which library is used for data manipulation?", "options": ["A. Pandas", "B. Turtle", "C. Tkinter", "D. Pygame"], "answer": "A. Pandas", "explanation": "Pandas helps manipulate and analyze structured data."},
            {"q": "What is data cleaning?", "options": ["A. Removing errors", "B. Drawing pictures", "C. Installing apps", "D. Writing games"], "answer": "A. Removing errors", "explanation": "Data cleaning handles missing, duplicate and incorrect data."}
        ],
        "Hard": [
            {"q": "What does overfitting mean?", "options": ["A. Model learns training data too closely", "B. Model has no data", "C. Data is deleted", "D. Model is always correct"], "answer": "A. Model learns training data too closely", "explanation": "Overfitting happens when a model performs well on training data but poorly on unseen data."},
            {"q": "Which metric is TP / (TP + FP)?", "options": ["A. Recall", "B. Precision", "C. Accuracy", "D. F1 only"], "answer": "B. Precision", "explanation": "Precision measures how many predicted positives are actually positive."}
        ]
    },

    "Mathematics": {
        "Easy": [
            {"q": "What is 5 × 6?", "options": ["A. 11", "B. 25", "C. 30", "D. 35"], "answer": "C. 30", "explanation": "5 multiplied by 6 equals 30."},
            {"q": "What is the square of 4?", "options": ["A. 8", "B. 12", "C. 16", "D. 20"], "answer": "C. 16", "explanation": "4 multiplied by 4 equals 16."}
        ],
        "Medium": [
            {"q": "What is 15% of 200?", "options": ["A. 15", "B. 20", "C. 30", "D. 40"], "answer": "C. 30", "explanation": "15/100 × 200 = 30."},
            {"q": "Solve: 3x = 18. What is x?", "options": ["A. 3", "B. 6", "C. 9", "D. 12"], "answer": "B. 6", "explanation": "Divide both sides by 3. x = 6."}
        ],
        "Hard": [
            {"q": "What is the derivative of x²?", "options": ["A. x", "B. 2x", "C. x³", "D. 2"], "answer": "B. 2x", "explanation": "Using the power rule, d(x²)/dx = 2x."},
            {"q": "What is the probability of getting a 6 on a fair die?", "options": ["A. 1/2", "B. 1/3", "C. 1/6", "D. 1"], "answer": "C. 1/6", "explanation": "There is one favourable outcome among six equally likely outcomes."}
        ]
    }
}

questions = topic_quizzes[quiz_topic][difficulty]



with st.form("topic_quiz_form"):
    selected_answers = []

    for i, q in enumerate(questions):
        st.write(f"**Question {i+1}: {q['q']}**")

        selected = st.radio(
            "Choose your answer:",
            q["options"],
            index=None,
            key=f"topic_quiz_{quiz_topic}_{difficulty}_{i}"
        )

        selected_answers.append(selected)

    quiz_submitted = st.form_submit_button("Submit Topic Quiz")

if quiz_submitted:
    if any(answer is None for answer in selected_answers):
        st.warning("Please answer all questions.")
    else:
        score = 0

        for i, q in enumerate(questions):
            if selected_answers[i] == q["answer"]:
                score += 1

               # Quiz Performance Analysis
        total_questions = len(questions)
        percentage = (score / total_questions) * 100
        wrong_answers = total_questions - score

        st.subheader("📊 Quiz Performance Analysis")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Questions", total_questions)
        col2.metric("Correct Answers", score)
        col3.metric("Wrong Answers", wrong_answers)

        st.metric("Your Percentage", f"{percentage:.0f}%")

        st.progress(percentage / 100)

        if percentage == 100:
            st.success("Excellent! Perfect score! 🌟")
            st.write("Tip: Try a harder difficulty level.")
        elif percentage >= 50:
            st.info("Good job! Keep practicing to improve.")
            st.write("Tip: Review the explanations for incorrect answers.")
        else:
            st.warning("Keep learning! Practice more to improve.")
            st.write("Tip: Revise the basic concepts and try again.")

        st.divider()

        st.subheader("📊 Topic Quiz Result")
        st.success(f"Your Score: {score}/{total_questions}")

        for i, q in enumerate(questions):
            if selected_answers[i] == q["answer"]:
                st.success(f"Question {i+1}: Correct!")
            else:
                st.error(f"Question {i+1}: Incorrect")

            st.write("Correct Answer:", q["answer"])
            st.info("💡 Explanation: " + q["explanation"])

        if score == len(questions):
            st.balloons()
            st.write("Excellent work!")
        else:
            st.write("Keep practicing. You can improve!")

        
