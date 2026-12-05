import pandas as pd

# فرض می‌کنیم دیتاست شما در یک فایل CSV به نام dataset.csv ذخیره شده است
df = pd.read_csv('processed_dataset.csv')

# تابعی که مقادیر ستون rate را تغییر می‌دهد
def transform_rate(rate):
    try:
        rate = float(rate)
        if rate >= 5:
            return 'positive'
        else:
            return 'negative'
    except ValueError:
        return 'negative'  # اگر مقدار rate عدد نباشد، می‌توانید رفتار دلخواه خود را تنظیم کنید

# اعمال تابع به ستون rate
df['rate'] = df['rate'].apply(transform_rate)

# ذخیره دیتاست جدید در یک فایل CSV جدید
df.to_csv('transformed_dataset.csv', index=False)

print("done!")
