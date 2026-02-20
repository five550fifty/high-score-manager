# 🏆 High Score Manager

Keep track of player scores from the command line with a clean, simple Python app.

---

## ✨ Highlights

| Feature                      | Description                               |
| ---------------------------- | ----------------------------------------- |
| 📂 Load scores               | Reads saved scores from `high_scores.txt` |
| 📊 Sorted leaderboard        | Displays scores from highest to lowest    |
| ➕ Add/update scores         | Updates only when a new score is higher   |
| 🔎 Player search             | Finds a player by name (case-insensitive) |
| ⌨️ Tab completion (optional) | Autocomplete player names when searching  |

---

## 🗂️ Project Structure

```text
high score manager/
├── High Score Manager.py   # Main application
├── high_scores.txt         # Score storage file
└── test.py                 # Readline autocomplete demo
```

---

## ⚙️ Requirements

- Python `3.8+`

Optional (for search autocomplete on Windows):

```bash
pip install pyreadline3
```

---

## 🚀 Run the App

From the project folder:

```bash
python "High Score Manager.py"
```

---

## 🧭 Menu

```text
1. Show High Scores
2. Add New Score
3. Search Player
4. Exit
```

---

## 📝 Score File Format

Each line in `high_scores.txt` must follow:

```text
player_name,score
```

Example:

```text
Alice,6
Bob,12
Charlie,9
```

Invalid lines are skipped automatically when loading.

---

## 📌 Behavior Notes

- Scores are stored as integers.
- Existing players are updated **only if** the new score is higher.
- Name matching is case-insensitive.

---

## 💡 Tip

If `high_scores.txt` doesn’t exist yet, the app starts with an empty leaderboard and creates/saves the file after adding scores.
