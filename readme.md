# 📒 Python Contact Book

A terminal-based **Contact Book** application developed in Python. It allows users to manage contacts across multiple categories. Built by **MHamza Zai**, this tool stores contacts locally using a JSON file, supporting add, update, delete, and view operations.

---

## 📌 Project Overview

- **Creator**: MHamza Zai
- **Main File**: `main.py`
- **Storage**: Local JSON file (`contacts.json`)
- **Interface**: Terminal-based menu

---

## ✅ Features

### 1. **Add Contact**

- Prompt the user for:
  - Category (from 5 predefined categories)
  - Valid name (4-10 characters, letters/numbers)
  - Valid number (exactly 11 digits)
- Automatically records the timestamp and stores in the appropriate category.

### 2. **Delete Contact (Moved to Bin)**

- Search by name or number within a selected category.
- Moves contact to a `Bin` section for soft deletion.

### 3. **Update Contact**

- Search and locate a contact by name or number.
- Change name and/or number with validations.
- Automatically updates the timestamp.

### 4. **Show Contacts**

- Allows browsing contacts within a selected category.
- Displays details in card format.

### 5. **Show Bin**

- Displays all deleted contacts from the `Bin`.
- Maintains original data for recovery or permanent removal.

### 6. **Clear Bin**

- Permanently deletes all contacts from the `Bin`.
- Asks for confirmation before deletion.

### 7. **Exit**

- Gracefully terminates the application.

---

## 🗂️ Categories

Contacts are organized into five main categories:

1. **Family**
2. **Friends**
3. **Partners**
4. **Relatives**
5. **Temporary Contacts**

---

## 🧠 Validations & Design

- **Name**: 4-10 characters (letters or digits only)
- **Number**: Must be 11 digits
- **Robust Input Handling**: For both category selection and data entry
- **Timestamping**: Each contact is time-stamped at addition and update
- **UUIDs**: Unique ID generated for each contact

---

## 📂 File Structure

- `main.py`: Contains all application logic
- `contacts.json`: Automatically created/stored contact data

---

## 🚀 Running the App

1. Make sure Python 3 is installed.
2. Run the program from terminal:

```bash
python main.py
```

---

## 📋 Requirements

- Python 3.x
- No external libraries required

---

## 💬 Feedback

Suggestions and improvements are always welcome! Created by **MHamza Zai** for efficient contact management in a simple, user-friendly format.

