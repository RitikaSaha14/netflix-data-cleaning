# netflix-data-cleaning
Data cleaning and preprocessing of a Netflix dataset using Python (Pandas)
# Netflix Dataset Cleaning Project

## 📌 Objective
To clean and preprocess a raw Netflix Movies and TV Shows dataset using Python (Pandas).

---

## 📁 Files Included

- `netflix_dataset_sample.csv`: Original dataset with potential duplicates and inconsistent formatting.
- `netflix_dataset_cleaned.csv`: Cleaned dataset with standardized columns, no missing values, and corrected data types.
- `data_cleaning.ipynb : Jupyter notebook with full preprocessing code and explanations.

---

## 🔧 Key Tasks Performed

- Checked and handled missing values using `.isnull()`
- Removed duplicate rows using `.drop_duplicates()`
- Standardized column names (lowercase, underscore-separated)
- Converted `date_added` to proper datetime format
- Cleaned text fields (e.g., `country`, `rating`, `listed_in`)
- Ensured correct data types (e.g., `release_year` as int)

---

## ✅ Tools Used

- Python 3
- Pandas
- Jupyter Notebook (for analysis and cleaning)

---
## 🧹 Changes Made During Data Cleaning

Here is a summary of the key changes performed on the raw Netflix dataset:

1. **Removed Duplicate Records**  
   - Ensured all rows were unique using `drop_duplicates()`.

2. **Handled Missing Values**  
   - Checked for missing data with `.isnull().sum()`
   - No missing values were found in this synthetic dataset.

3. **Standardized Column Headers**  
   - Converted to lowercase and replaced spaces with underscores  
   - Example: `Date Added` → `date_added`

4. **Fixed Date Format**  
   - Converted `date_added` from string to `datetime` format  
   - Format: `dd-mm-yyyy`

5. **Corrected Data Types**  
   - Converted `release_year` to `int`  
   - Verified and corrected types for other columns if necessary

6. **Cleaned Text Fields**  
   - Trimmed whitespace in text fields like `title`, `director`, `cast`, etc.  
   - Standardized `country`, `rating`, and `listed_in` values

7. **Saved a Cleaned Version of the Dataset**  
   - Output file: `netflix_dataset_cleaned.csv`

These changes improve consistency, readability, and ensure the dataset is ready for analysis or modeling.


## 📷 Screenshots
*SAMPLE DATA
<img width="1920" height="1080" alt="sampledata" src="https://github.com/user-attachments/assets/09f19978-369f-4db4-8ab0-b1f6fbfccadb" />


*CLEAN DATA
<img width="1920" height="1080" alt="cleaneddata" src="https://github.com/user-attachments/assets/f5d28111-453f-4e18-8436-80e531560f26" />





---

## 💡 Author
Ritika Saha
