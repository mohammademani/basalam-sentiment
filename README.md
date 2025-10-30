basalam-sentiment
# تحلیل احساسات نظرات سایت باسلام با ParsBERT  
===

# Sentiment Analysis of Bassalam Comments using ParsBERT

# 

# ---

# 

# \## مرور کلی | Overview

# این پروژه شامل پیش‌پردازش، تحلیل exploratory و فاین‌تون مدل ParsBERT روی ۱٫۷ میلیون نظر تمیز‌شده‌ی سایت باسلام است؛ در نهایت یک وب‌اپلیکیشن Streamlit برای تست سریع مدل تحویل داده می‌شود.  

# This project covers preprocessing, EDA and fine-tuning ParsBERT on 1.7 M cleaned Bassalam comments; a Streamlit web-app is provided for quick inference.

# 

# ---

# 

# \## دیتاست | Dataset

# دیتاست خام از \[کگل](https://www.kaggle.com/datasets/radeai/basalam-comments-and-products) دریافت شده؛ به‌دلیل حجم بالا فقط لینک قرار داده شده است.  

# Raw dataset is fetched from \[Kaggle](https://www.kaggle.com/datasets/radeai/basalam-comments-and-products); only link is provided because of size.

# 

# ---

# 

# \## اقدامات انجام‌شده | What has been done

# \- حذف ستون‌های غیرضروری و نگه‌داشتن `\_id`, `productId`, `user\_id`, `description`, `star`  

# \- حذف نظرات بدون متن (ماندن ۱٫۷ M رکورد معتبر)  

# \- اتصال نظرات به جدول محصولات از طریق `productId`  

# \- محاسبه‌ی تعداد نظرات ۵ستاره برای هر محصول  

# \- تحلیل آماری: طول نظرات، توزیع ستاره‌ها، واژه‌های پرتکرار در نظرات ۱ و ۵ ستاره  

# \- تمیزسازی متن فارسی و ساخت نسخه‌ی `cleaned\_description\_v1`  

# \- فاین‌تون مدل ParsBERT و مقایسه با برچسب‌های ستاره‌ای  

# 

# \- Dropped redundant cols; kept key columns  

# \- Removed empty reviews (1.7 M valid rows left)  

# \- Joined reviews to products via `productId`  

# \- Computed #five-star reviews per product  

# \- EDA: review length, star distribution, top words in 1 \& 5 star reviews  

# \- Persian text cleaning → `cleaned\_description\_v1`  

# \- Fine-tuned ParsBERT and evaluated against star labels  

# 

# ---

# 

\## ساختار فایل‌ها | Project structure

notebooks/
===

# ├── 01\_data\_preprocessing.ipynb

# └── 02\_bert\_finetuning.ipynb

# models/

# └── parsbert\_finetuned/        # لینک دانلود / download link

# app.py

# requirements.txt

README.md






===

# ---

# 

# \## نصب و اجرا | Install \& Run

# ```bash

# \# نصب وابستگی‌ها / install deps

# pip install -r requirements.txt

# 

# \# اجرای وب‌اپلیکیشن / run web-app

# streamlit run app.py

