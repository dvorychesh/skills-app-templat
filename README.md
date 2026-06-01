# Claude Skills — סקילס לתהליך פיתוח מסודר

Skills עבור [Claude Code](https://claude.ai/code) שמגדירים תהליך פיתוח מסודר, תבנית Blueprint, ו-QA Checklist.

---

## מה יש כאן

| קובץ | תיאור | פקודה |
|------|-------|-------|
| `skills/dev-workflow.md` | תהליך פיתוח 5 שלבים — Blueprint → Build → QA → Package → Ship | `/dev-workflow` |
| `templates/BLUEPRINT_TEMPLATE.md` | תבנית מסמך Blueprint לכל פרויקט | בשימוש אוטומטי |

---

## התקנה מהירה

```bash
python install.py
```

הסקריפט מעתיק את הקבצים למקום הנכון אוטומטית.

---

## התקנה ידנית

### Windows
```
skills/dev-workflow.md  →  C:\Users\[שם]\AppData\Roaming\Claude\skills\dev-workflow.md
templates/BLUEPRINT_TEMPLATE.md  →  C:\Users\[שם]\AppData\Roaming\Claude\templates\BLUEPRINT_TEMPLATE.md
```

### Mac / Linux
```
skills/dev-workflow.md  →  ~/.claude/skills/dev-workflow.md
templates/BLUEPRINT_TEMPLATE.md  →  ~/.claude/templates/BLUEPRINT_TEMPLATE.md
```

---

## שימוש

### פרויקט חדש
```
/dev-workflow
```
Claude ישאל 7 שאלות וייצר `BLUEPRINT.md` בתיקיית הפרויקט.

### לפני כל build / exe
```
/dev-workflow qa
```
מריץ 30+ בדיקות QA. אם יש ❌ — לא בונים exe.

### בדיקת מצב שלב
```
/dev-workflow phase
```
מציג מה הושלם ומה נותר לפני השלב הבא.

---

## 5 השלבים

```
📋 PHASE 1 — Blueprint    לפני שורת קוד אחת
🏗  PHASE 2 — Build        כתיבה עם syntax checkpoints
🔍 PHASE 3 — QA           30+ בדיקות שיטתיות
📦 PHASE 4 — Package      build + smoke test
🚀 PHASE 5 — Ship         changelog + הפצה
```

---

## כללי ברזל

1. **Blueprint לפני קוד** — אין שורת קוד לפני `BLUEPRINT.md`
2. **QA לפני build** — `/dev-workflow qa` חייב לעבור
3. **Feature freeze** — לא מוסיפים features כשהנוכחית שבורה
4. **Syntax check** — אוטומטי אחרי כל קובץ
5. **שגיאות אנושיות** — אף פעם לא traceback למשתמש
6. **Progress ברור** — המשתמש תמיד יודע מה קורה
7. **שמירת מצב** — תוצאה אחרונה נשמרת תמיד

---

## רישיון

MIT — חינמי לשימוש, שינוי והפצה.
