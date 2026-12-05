import pandas as pd
import re
import nltk
from word2number import w2n
from contractions import contractions_dict
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS
from nltk.stem import WordNetLemmatizer

# دانلود منابع مورد نیاز
nltk.download('stopwords')
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('omw-1.4')

# تعریف lemmatizer از nltk
lemmatizer = WordNetLemmatizer()

# خواندن دیتاست
df = pd.read_csv('cleaned_dataset.csv')

# تبدیل حروف به حروف کوچک
df['comments'] = df['comments'].str.lower()

# تابع برای تبدیل اعداد به کلمات
def convert_numbers(text):
    return re.sub(r'\d+', lambda x: str(w2n.word_to_num(x.group())), text)

# پاک کردن علائم نقطه‌گذاری و علائم لهجه
def remove_punctuation(text):
    text = re.sub(r'[^\w\s]', '', text)  # حذف علائم نقطه‌گذاری
    text = re.sub(r'\s+', ' ', text).strip()  # حذف فضاهای خالی اضافی
    return text

# تابع برای بسط دادن اختصارها
def expand_contractions(text, contractions_dict=contractions_dict):
    pattern = re.compile('({})'.format('|'.join(contractions_dict.keys())), 
                         flags=re.IGNORECASE | re.DOTALL)
    def expand_match(contraction):
        match = contraction.group(0)
        expanded_contraction = contractions_dict.get(match.lower())
        return expanded_contraction
    
    expanded_text = pattern.sub(expand_match, text)
    return expanded_text

# تابع برای پاک کردن کلمات بی‌اثر
def remove_stopwords(text):
    stop_words = set(stopwords.words('english')).union(ENGLISH_STOP_WORDS)
    words = nltk.word_tokenize(text)
    filtered_words = [word for word in words if word not in stop_words]
    return ' '.join(filtered_words)

# تابع برای ریشه‌یابی کلمات
def lemmatize_text(text):
    words = nltk.word_tokenize(text)
    lemmatized_words = [lemmatizer.lemmatize(word) for word in words]
    return ' '.join(lemmatized_words)

# تابع برای حذف کاراکترهای خاص
def remove_special_characters(text):
    text = re.sub(r'[-_&]', '', text)  # حذف کاراکترهای خاص مانند "-", "_", "&"
    return text

# اعمال توابع روی ستون نظرات
df['comments'] = df['comments'].apply(lambda x: convert_numbers(x))
df['comments'] = df['comments'].apply(lambda x: remove_special_characters(x))  # اعمال حذف کاراکترهای خاص
df['comments'] = df['comments'].apply(lambda x: remove_punctuation(x))
df['comments'] = df['comments'].apply(lambda x: expand_contractions(x))
df['comments'] = df['comments'].apply(lambda x: remove_stopwords(x))
df['comments'] = df['comments'].apply(lambda x: lemmatize_text(x))

# ذخیره دیتاست جدید به فایل CSV
df.to_csv('processed_dataset.csv', index=False)
print("done")
