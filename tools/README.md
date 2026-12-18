# استقبال كتب الترم الثاني

كل كتاب له مسار ثابت في `files/term2/`. أول ما نسخة نهائية توصل:

1. حطّها بنفس الاسم بالظبط (استبدال، من غير أي اسم جديد):

   | الصف | المسار |
   |---|---|
   | أولى ابتدائي | `files/term2/p1-book.pdf` |
   | تانية ابتدائي | `files/term2/p2-book.pdf` |
   | تالتة ابتدائي | `files/term2/p3-book.pdf` |
   | رابعة ابتدائي | `files/term2/p4-book.pdf` |
   | خامسة ابتدائي | `files/term2/p5-book.pdf` |
   | سادسة ابتدائي | `files/term2/p6-book.pdf` |

2. اتأكد من البصمة المعتمدة قبل الرفع:
   `md5sum files/term2/pN-book.pdf` ولازم تطابق البصمة اللي وصلت من المراجع.

3. شغّل `python3 tools/books.py` — بيقرا عدد الصفحات والحجم والبصمة من الملف نفسه
   ويكتب `books-meta.json`. صفحة المكتبة بتقرأ الأرقام من الملف ده، فمش محتاجة أي تعديل يدوي.

4. ارفع الملف + `books-meta.json` مع بعض في نفس الدفعة.

5. بعد النشر، نزّل الملف من اللايف واعمل مقارنة:
   `curl -s -o /tmp/live.pdf 'https://basemhreaz-cloud.github.io/sav-archive-9f4c2/files/term2/pN-book.pdf?cb=<timestamp>'`
   ثم `cmp /tmp/live.pdf files/term2/pN-book.pdf` — لازم يطلع متطابق،
   و`pdfinfo /tmp/live.pdf | grep Pages` لازم يطابق الرقم اللي في `books-meta.json`.

ملاحظة: أرقام الصفحات على صفحة المكتبة بتيجي من `books-meta.json` أولًا، ولو الملف مش موجود
بترجع للرقم المخزّن في بيانات المكتبة. يعني أي كتاب جديد بيتحدّث رقمه لوحده بمجرد تشغيل السكربت.
