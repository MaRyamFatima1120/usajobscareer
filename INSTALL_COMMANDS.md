# Django Install - Correct Commands

## ✅ **Current Status:**
- Virtual environment activate hai ✅
- Project folder mein hain ✅
- Ab Django install karna hai

---

## 🔧 **Option 1: Direct pip command (Try ye pehle)**

Virtual environment activate hone ke baad directly `pip` command use kar sakte hain:

```bash
pip install -r requirements.txt
```

---

## 🔧 **Option 2: Python -m pip (Agar Option 1 kaam na kare)**

```bash
python -m pip install -r requirements.txt
```

**Important:** Space ensure karein commands ke beech mein!

---

## 🔧 **Option 3: Direct Django Install (Agar requirements.txt issue ho)**

```bash
pip install Django
```

Ya:

```bash
pip install Django>=4.2.0
pip install python-decouple
```

---

## ✅ **Verify Installation:**

```bash
pip show django
```

Ya:

```bash
python manage.py --version
```

---

## 📋 **Complete Steps:**

```bash
# 1. Ensure virtual environment is activated
# (venv) dikhna chahiye

# 2. Install Django
pip install -r requirements.txt

# 3. Verify
pip show django

# 4. Database setup
python manage.py migrate

# 5. Run server
python manage.py runserver
```

---

## ⚠️ **Common Issues:**

**Issue:** Command properly execute nahi hoti
**Solution:** 
- Space check karein commands ke beech mein
- Command ek baar mein properly type karein
- Enter press karein

**Issue:** requirements.txt file nahi mil rahi
**Solution:**
```bash
dir requirements.txt
```
File check karein

---

**Ab Option 1 try karein - `pip install -r requirements.txt` 🚀**

