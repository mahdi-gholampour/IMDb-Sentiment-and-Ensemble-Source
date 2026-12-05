import pandas as pd 

# فرض می‌کنیم دیتاست در یک فایل CSV به نام dataset.csv ذخیره شده است
#  می‌توان مسیر فایل خود را به جای 'dataset.csv' قرار داد
df = pd.read_csv('movierating.csv')

# تبدیل ستون rating به نوع عددی، و اگر تبدیل ممکن نبود، مقدار NaN قرار می‌گیرد
df['rate'] = pd.to_numeric(df['rate'], errors='coerce')

# حذف ردیف‌هایی که مقدار NaN در ستون rating دارند
df_clean = df.dropna(subset=['rate'])

# ذخیره دیتاست پاک شده در یک فایل CSV جدید
df_clean.to_csv('cleaned_dataset.csv', index=False)

print("done!")