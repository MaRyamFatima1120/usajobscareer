# Next Steps - Django Install

## ✅ **Step 1: Virtual Environment - DONE**
Aapka virtual environment activate ho gaya hai - `(venv)` dikh raha hai.

## 🔄 **Step 2: Project Folder mein Jao**

Ab aapko `E:\usajobscareers` folder mein jana hai:

```bash
cd E:\usajobscareers
```

Ya agar aap already project folder mein hain to continue karein.

---

## 📦 **Step 3: Django Install Karein**

Virtual environment activate hone ke baad ye command run karein:

```bash
python -m pip install -r requirements.txt
```

**Ya agar requirements.txt nahi hai to:**

```bash
python -m pip install Django>=4.2.0,<5.0.0
python -m pip install python-decouple
```

**Expected Output:**
```
Collecting Django>=4.2.0,<5.0.0
  Downloading django-4.2.x...
Successfully installed Django-4.2.x ...
```

**Time:** 2-5 minutes (internet speed ke basis par)

---

## ✅ **Step 4: Installation Verify Karein**

```bash
python -m pip show django
```

Ya:

```bash
python manage.py --version
```

**Expected:** Django version dikhega (4.2.x)

---

## 🗄️ **Step 5: Database Setup**

```bash
python manage.py migrate
```

**Kya hoga:**
- Database tables create honge
- `db.sqlite3` file bani

---

## 🚀 **Step 6: Server Run Karein**

```bash
python manage.py runserver
```

**Expected Output:**
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

---

## 🌐 **Step 7: Browser Mein Test**

Browser mein ye URLs open karein:

- http://127.0.0.1:8000/ - Homepage
- http://127.0.0.1:8000/about/ - About page
- http://127.0.0.1:8000/contact/ - Contact page

---

## ⚠️ **Important Notes:**

1. **Virtual environment** activate rehna chahiye - `(venv)` dikhna chahiye
2. **Project folder** mein hona chahiye - `E:\usajobscareers`
3. **pip** ki jagah `python -m pip` use karein

---

## 📋 **Complete Command Sequence:**

```bash
# 1. Project folder mein jao
cd E:\usajobscareers

# 2. Virtual environment activate (agar nahi hai)
venv\Scripts\activate

# 3. Django install
python -m pip install -r requirements.txt

# 4. Database setup
python manage.py migrate

# 5. Server run
python manage.py runserver
```

---

**Ab aap Step 3 (Django install) se continue karein! 🚀**

