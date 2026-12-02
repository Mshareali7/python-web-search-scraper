import urllib.parse
import urllib.request
import re

# جملة البحث المستهدفة
query = "افضل مطعم في العقبه "
encoded_query = urllib.parse.quote(query)
url = f"https://html.duckduckgo.com/html/?q={encoded_query}"

# إعدادات المتصفح الوهمية عشان موقع البحث يقبل الاتصال
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'}
req = urllib.request.Request(url, headers=headers)

print("جاري الاتصال بالإنترنت والبحث التلقائي...")
response = urllib.request.urlopen(req)
html_content = response.read().decode('utf-8')

print("✅ تم جلب بيانات الويب بنجاح!")

# البحث الذكي: استخراج أي جملة تحتوي على كلمة "مدارس" من جوه الصفحة مباشرة
schools_found = re.findall(r'<a class="result__snippet"[^>]*>(.*?)</a>', html_content)

print("\n--- 🏫 النتائج المستخرجة تلقائياً من الإنترنت ---")
if schools_found:
    # طباعة أول 3 نتائج حقيقية تم استخراجها من الويب
    count = 1
    for item in schools_found:
        clean_text = item.strip()
        clean_text = re.sub(r'<[^>]+>', ' ', clean_text)
        if len(clean_text) > 10: # نتأكد أن الجملة مفيدة ومش مجرد رمز قصير
            print(f"النتيجة {count}: {clean_text}")
            count += 1
            if count > 4: 
                break
else:
    print("حجم محتوى الصفحة المستلمة:", len(html_content), "حرف")
