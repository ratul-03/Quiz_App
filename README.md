# 🧠 General Knowledge Quiz (Python CLI Project)

## 📌 Overview

This is a **command-line based General Knowledge Quiz application** built using Python. The program presents 20 multiple-choice questions to the user, evaluates responses, and calculates a final score based on performance.

It is designed as a beginner-friendly project to practice:

* Control flow (if-else, loops)
* Lists and data structures
* User input handling
* Basic program structure

---

## ⚙️ Features

* ✅ 20 pre-defined general knowledge questions
* ✅ Multiple-choice answers (4 options per question)
* ✅ Real-time feedback (correct / incorrect)
* ✅ Score tracking system
* ✅ Negative marking for wrong answers
* ✅ Early termination after exceeding mistake limit

---

## 🧮 Marking System

* ✔️ +1 mark for each correct answer
* ❌ -1 mark for each wrong answer
* 🚫 Quiz ends if mistakes exceed **3**

---

## 📂 Project Structure

```
quiz-project/
│
├── main.py                # Main quiz logic
├── question_answer.py     # Questions and options data
└── README.md              # Project documentation
```

---

## 🧾 How It Works

1. The program starts by displaying a welcome message.
2. Questions are shown one by one.
3. User selects an answer (1–4).
4. The program checks:

   * If correct → score increases
   * If wrong → score decreases + mistake count increases
5. If mistakes > 3 → quiz ends immediately
6. Final score and mistake count are displayed

---

## ▶️ How to Run

### Step 1: Install Python

Make sure Python is installed:

```
python --version
```

### Step 2: Run the program

```
python main.py
```

---

## 💡 Example Interaction

```
What is the capital of France?

1. Paris       2. Rome
3. Berlin      4. Madrid

Enter your answer: 1
Congratulation! You have choose right option
```

---

## ⚠️ Limitations

* No input validation (user must enter numbers 1–4)
* Questions are static (hardcoded)
* No persistence (score is not saved)

---

## 🚀 Possible Improvements

* Add input validation (handle invalid input)
* Randomize question order
* Store questions in a file (JSON or database)
* Add difficulty levels
* Add timer per question
* Convert into GUI (Tkinter / Web app)

---

## 🧠 Learning Outcomes

By building this project, you will understand:

* How to structure a Python program
* How to manage data using lists
* How to implement logic using loops and conditions
* How to design simple CLI applications

---

## 📜 License

This project is open-source and free to use for learning purposes.

---

## 👨‍💻 Author

Created as a beginner Python practice project.
