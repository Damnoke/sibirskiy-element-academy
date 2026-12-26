import streamlit as st
import sqlite3
import time

DB_FILE = "academy.db"

ACADEMY_DATA = {
    "Математика": {
        "Разность квадратов": {
            "lesson": """**Формула разности квадратов:**
a² - b² = (a - b)(a + b)

Пример: x² - 9 = (x - 3)(x + 3).

**Квадрат суммы:**
(a + b)² = a² + 2ab + b²

Пример: (x + 2)² = x² + 4x + 4.""",
            "questions": [
                {"q": "Чему равно a² - b²?", "options": ["(a - b)(a + b)", "(a + b)²", "a² + b²", "2ab"], "answer": 0, "explain": "Это формула разности квадратов."},
                {"q": "Разложите x² - 9 на множители.", "options": ["(x - 3)(x + 3)", "(x - 9)(x + 1)", "(x - 3)²", "(x + 3)²"], "answer": 0, "explain": "9 = 3², поэтому x² - 9 = (x - 3)(x + 3)."},
                {"q": "Чему равно (x + 2)²?", "options": ["x² + 4x + 4", "x² + 2x + 4", "x² + 4", "x² + 4x + 2"], "answer": 0, "explain": "Квадрат суммы: a² + 2ab + b²."}
            ]
        }
    },
    "Русский язык": {
        "Правописание -тся и -ться": {
            "lesson": """**Правило:**
Задай вопрос к глаголу.
- Если вопрос «что делает?» (нет ь в вопросе) → пишем **-тся**.
- Если вопрос «что делать?» (есть ь в вопросе) → пишем **-ться**.

Примеры:
- Он учится (что делает?) — без ь.
- Надо учиться (что делать?) — с ь.""",
            "questions": [
                {"q": "В каком случае пишется -ться?", "options": ["Если вопрос «что делать?»", "Если вопрос «что делает?»", "Всегда", "Никогда"], "answer": 0, "explain": "Ь пишется, если в вопросе есть ь: что делать?"},
                {"q": "Как правильно: «Он ... в школе»?", "options": ["учится", "учиться", "учитсяь", "учитсяься"], "answer": 0, "explain": "Проверяем: он (что делает?) учится — без ь."},
                {"q": "Как правильно: «Нужно ... к экзамену»?", "options": ["готовиться", "готовится", "готовитсяь", "готовитьсяь"], "answer": 0, "explain": "Нужно (что делать?) готовиться — с ь."}
            ]
        }
    },
    "Химия": {
        "Валентность и простые формулы": {
            "lesson": """**Валентность** — способность атома соединяться с другими атомами.
H (водород) — валентность I.
O (кислород) — валентность II.

Формула воды: H₂O (два H на один O).
Формула углекислого газа: CO₂ (один C и два O).""",
            "questions": [
                {"q": "Какова валентность кислорода в H₂O?", "options": ["II", "I", "III", "0"], "answer": 0, "explain": "Кислород обычно двухвалентен."},
                {"q": "Формула углекислого газа?", "options": ["CO₂", "CO", "C₂O", "O₂C"], "answer": 0, "explain": "Углерод и два кислорода: CO₂."},
                {"q": "Сколько атомов водорода в H₂O?", "options": ["2", "1", "3", "0"], "answer": 0, "explain": "Индекс 2 означает два атома H."}
            ]
        }
    },
    "Биология": {
        "Строение клетки": {
            "lesson": """**Основные части клетки:**
- **Ядро** — хранит наследственную информацию.
- **Митохондрии** — «энергостанции» клетки.
- **Рибосомы** — синтез белка.
- **Клеточная мембрана** — защита и обмен веществ.""",
            "questions": [
                {"q": "Какой органоид называют «энергостанцией» клетки?", "options": ["Митохондрии", "Ядро", "Рибосомы", "Мембрана"], "answer": 0, "explain": "Митохондрии вырабатывают энергию."},
                {"q": "Где хранится наследственная информация?", "options": ["В ядре", "В митохондриях", "В рибосомах", "В мембране"], "answer": 0, "explain": "Ядро хранит ДНК."},
                {"q": "Что синтезируют рибосомы?", "options": ["Белки", "Жиры", "Углеводы", "Воду"], "answer": 0, "explain": "Рибосомы отвечают за синтез белка."}
            ]
        }
    }
}

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS attempts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        subject TEXT,
        topic TEXT,
        question TEXT,
        is_correct INTEGER,
        timestamp TEXT
    )''')
    conn.commit()
    conn.close()

def log_attempt(subject, topic, question, is_correct):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("INSERT INTO attempts (subject, topic, question, is_correct, timestamp) VALUES (?, ?, ?, ?, ?)",
              (subject, topic, question, int(is_correct), time.strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    conn.close()

def get_stats():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT COUNT(*), SUM(is_correct) FROM attempts")
    total, correct = c.fetchone()
    conn.close()
    total = total or 0
    correct = correct or 0
    accuracy = (correct / total * 100) if total else 0.0
    return total, correct, accuracy

init_db()

st.set_page_config(page_title="Сибирский Элемент: Академия", page_icon="🎓", layout="wide")
st.title("🎓 Сибирский Элемент: Академия")
st.caption("MVP v0.1 — базовый уровень")

subjects = list(ACADEMY_DATA.keys())
subject = st.sidebar.selectbox("Предмет", subjects)
topics = list(ACADEMY_DATA[subject].keys())
topic = st.sidebar.selectbox("Тема", topics)
topic_data = ACADEMY_DATA[subject][topic]

tab_lesson, tab_quiz, tab_stats = st.tabs(["📖 Лекция", "📝 Тест", "📊 Прогресс"])

with tab_lesson:
    st.subheader(topic)
    st.markdown(topic_data["lesson"])

with tab_quiz:
    st.subheader(f"Тест: {topic}")
    answers = {}
    for i, q in enumerate(topic_data["questions"]):
        st.markdown(f"**{i+1}. {q['q']}**")
        choice = st.radio("Выберите ответ:", q["options"], key=f"q_{subject}_{topic}_{i}", label_visibility="collapsed")
        answers[i] = choice

    if st.button("Проверить ответы", type="primary"):
        correct_count = 0
        for i, q in enumerate(topic_data["questions"]):
            user_answer = answers[i]
            correct_option = q["options"][q["answer"]]
            is_correct = (user_answer == correct_option)

            if is_correct:
                correct_count += 1
                st.success(f"Вопрос {i+1}: верно ✅")
            else:
                st.error(f"Вопрос {i+1}: неверно ❌. Правильно: **{correct_option}**. {q.get('explain', '')}")

            log_attempt(subject, topic, q["q"], is_correct)

        st.info(f"Результат: {correct_count} из {len(topic_data['questions'])}")

with tab_stats:
    total, correct, accuracy = get_stats()
    col1, col2, col3 = st.columns(3)
    col1.metric("Всего ответов", total)
    col2.metric("Верных", correct)
    col3.metric("Точность", f"{accuracy:.1f}%")
    if total == 0:
        st.info("Пока нет попыток. Пройди тест — статистика появится.")
