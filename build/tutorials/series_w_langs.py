# -*- coding: utf-8 -*-
"""Episode 60 in the other series languages: tr, uk, uz, ka, hy, fa, ur.

One entry per beat of series_w.EP60, in the same order. A string is the subtitle and the narration; a dict adds
'label' (the caption of a beat that names its own in English) and 'say' where the voice should read differently.
Button and menu names are the portal's own, from aegis-owner-web origin/main src/locales/<lang>/common.json
(nav.bookings, bookingsPage.viewTolls / viewViolations, bookingTolls.manual.email / sms / sendInvoice /
openInvoice, bookingTolls.payments / retryPayment, bookings.violations.chargeCard / chargePending,
referToCollections.menu).
"""

LANGS = {}

# ----------------------------------------------------------------------------------------------- tr
LANGS['tr'] = dict(
    title='Turo rezervasyonları: elle tahsil edin veya fatura gönderin',
    sub='Turo misafirinden kendiliğinden tahsilat yapılmaz, ona yazılmaz: geçerli kartı siz tahsil edersiniz ya da '
        'tek bir Stripe faturası gönderirsiniz',
    lines=[
        dict(text='Bir Turo rezervasyonunda portal, geçiş ücretleri veya cezalar için misafirin kartından asla '
                  'kendiliğinden tahsilat yapmaz ve ona kendiliğinden yazmaz. Kararı siz, elle verirsiniz.',
             label='Turo rezervasyonları'),
        dict(text='Rezervasyonlar bölümünü açın. Turo rezervasyonunun satır menüsünde Geçiş Ücretlerini '
                  'Görüntüle\'ye basın.', label='Geçiş Ücretlerini Görüntüle'),
        dict(text='Üstte sarı bir panel var. E-posta, SMS veya ikisini işaretleyin ve Sürücüye Stripe faturası '
                  'gönder\'e basın.', label='Fatura gönderin'),
        'Sürücü, bu rezervasyonda hâlâ ödenmemiş her şey için tek bir Stripe ödeme bağlantısı alır: geçiş ücretleri '
        've cezalar birlikte. Panel tutarı gösterir, Faturayı aç faturayı açar.',
        dict(text='Misafirin geçerli bir kartı varsa onun yerine kartı tahsil edebilirsiniz. Ödemeler sekmesinde '
                  'henüz ödenmemiş her günün turuncu bir oku var: Ödemeyi tekrar dene. Kartı tahsil etmek için '
                  'basın.', label='Kartı tahsil edin'),
        dict(text='Cezalar için aynı satır menüsünde İhlalleri Görüntüle\'ye basın. Henüz tahsil edilmemiş her '
                  'cezada Karttan tahsil et düğmesi var.', label='Karttan tahsil et'),
        'Basın, o ceza bir sonraki tahsilat turunu bekler: satırda Tahsilat kuyrukta yazar. Geçerli kart yoksa '
        'portal reddeder ve bunun yerine fatura göndermenizi söyler.',
        dict(text='Turo size bu geçiş ücretlerini geri ödediğinde, onları içeren açık fatura kendiliğinden iptal '
                  'edilir. Turo yalnızca bir kısmını öderse faturanın tamamı iptal edilir: kalanı için aynı düğmeyle '
                  'yeni bir fatura gönderin.', label='Turo size geri öder'),
        dict(text='Hâlâ ödenmedi mi? Aynı satır menüsünde Tahsilata devret. 53. bölüm nasıl yapılacağını gösterir.',
             label='Tahsilata devret'),
    ])

# ----------------------------------------------------------------------------------------------- uk
LANGS['uk'] = dict(
    title='Бронювання Turo: списання вручну або рахунок',
    sub='З гостя Turo нічого не списується і йому нічого не надсилається саме собою: ви списуєте з робочої картки '
        'або надсилаєте один рахунок Stripe',
    lines=[
        dict(text='У бронюванні Turo портал ніколи сам не списує гроші з картки гостя і сам не пише гостю — ні за '
                  'платні дороги, ні за штрафи. Вирішуєте ви, вручну.', label='Бронювання Turo'),
        dict(text='Відкрийте Бронювання. У меню рядка бронювання Turo натисніть Платні дороги.',
             label='Платні дороги'),
        dict(text='Угорі — жовта панель. Позначте Email, SMS або обидва і натисніть Надіслати водієві рахунок Stripe.',
             label='Надіслати рахунок'),
        'Водій отримує одне посилання Stripe на оплату всього, що ще не сплачено за цим бронюванням: платні дороги '
        'і штрафи разом. Панель показує суму, а Відкрити рахунок відкриває його.',
        dict(text='Якщо в гостя є робоча картка, можна натомість списати з неї. На вкладці Платежі кожен ще не '
                  'сплачений день має помаранчеву стрілку — Повторити платіж. Натисніть її, щоб списати з картки.',
             label='Списати з картки'),
        dict(text='Для штрафів натисніть Порушення в тому ж меню рядка. Кожен ще не списаний штраф має кнопку '
                  'Списати з картки.', label='Списати з картки'),
        'Натисніть її, і цей штраф чекає наступного списання: у рядку написано Списання в черзі. Без робочої картки '
        'портал відмовить і порадить натомість надіслати рахунок.',
        dict(text='Коли Turo відшкодує вам ці платні дороги, відкритий рахунок на них скасовується сам. Якщо Turo '
                  'сплатить лише частину, скасовується весь рахунок: надішліть новий на решту тією ж кнопкою.',
             label='Turo відшкодовує'),
        dict(text='Досі не сплачено? Передати колекторам — у тому ж меню рядка. Як це зробити, показує епізод 53.',
             label='Передати колекторам'),
    ])

# ----------------------------------------------------------------------------------------------- uz
LANGS['uz'] = dict(
    title="Turo bronlari: qo'lda yeching yoki hisob-faktura yuboring",
    sub="Turo mehmonidan o'z-o'zidan pul yechilmaydi va unga yozilmaydi: ishlaydigan kartadan siz yechasiz yoki "
        "bitta Stripe hisob-fakturasini yuborasiz",
    lines=[
        dict(text="Turo bronida portal yo'l to'lovlari yoki jarimalar uchun mehmon kartasidan hech qachon o'zi pul "
                  "yechmaydi va unga o'zi yozmaydi. Siz qo'lda hal qilasiz.", label='Turo bronlari'),
        dict(text="Bronlar bo'limini oching. Turo broni qatori menyusida Yo'l to'lovlarini ko'rish tugmasini bosing.",
             label="Yo'l to'lovlarini ko'rish"),
        dict(text="Tepada sariq panel bor. Email, SMS yoki ikkalasini belgilang va Haydovchiga Stripe "
                  "hisob-fakturasini yuborish tugmasini bosing.", label='Hisob-faktura yuboring'),
        "Haydovchi bu bron bo'yicha hali to'lanmagan hamma narsa uchun bitta Stripe to'lov havolasini oladi: yo'l "
        "to'lovlari va jarimalar birga. Panel summani ko'rsatadi, Hisob-fakturani ochish uni ochadi.",
        dict(text="Mehmonda ishlaydigan karta bo'lsa, uning o'rniga kartadan yechishingiz mumkin. To'lovlar "
                  "yorlig'ida hali to'lanmagan har bir kunda to'q sariq strelka bor: To'lovni qayta urinish. Kartadan "
                  "yechish uchun uni bosing.", label='Kartadan yeching'),
        dict(text="Jarimalar uchun o'sha qator menyusida Jarimalarni ko'rish tugmasini bosing. Hali yechilmagan har "
                  "bir jarimada Kartadan yechish tugmasi bor.", label='Kartadan yechish'),
        "Bosing, va o'sha jarima keyingi yechish navbatini kutadi: qatorda Yechish navbatda deb yoziladi. "
        "Ishlaydigan karta bo'lmasa, portal rad etadi va o'rniga hisob-faktura yuborishni aytadi.",
        dict(text="Turo sizga bu yo'l to'lovlarini qoplaganda, ularni o'z ichiga olgan ochiq hisob-faktura o'zi "
                  "bekor qilinadi. Turo faqat bir qismini to'lasa, butun hisob-faktura bekor qilinadi: qolgani uchun "
                  "o'sha tugma bilan yangisini yuboring.", label='Turo qoplaydi'),
        dict(text="Hali ham to'lanmadimi? O'sha qator menyusida Undiruvchilarga topshirish. 53-qism buni qanday "
                  "qilishni ko'rsatadi.", label='Undiruvchilarga topshirish'),
    ])

# ----------------------------------------------------------------------------------------------- ka
LANGS['ka'] = dict(
    title='Turo-ს ჯავშნები: ჩამოჭერით ხელით ან გაგზავნეთ ინვოისი',
    sub='Turo-ს სტუმარს თავისით არაფერი ეჭრება და არაფერი ეგზავნება: თქვენ ჩამოჭრით მოქმედი ბარათიდან ან '
        'გაუგზავნით ერთ Stripe ინვოისს',
    lines=[
        dict(text='Turo-ს ჯავშანზე პორტალი არასოდეს ჩამოჭრის თავისით სტუმრის ბარათიდან და არც თავისით წერს მას — '
                  'არც გზის საფასურზე, არც ჯარიმებზე. თქვენ წყვეტთ, ხელით.', label='Turo-ს ჯავშნები'),
        dict(text='გახსენით ჯავშნები. Turo-ს ჯავშნის სტრიქონის მენიუში დააჭირეთ გადასახადების ნახვას.',
             label='გადასახადების ნახვა'),
        dict(text='ზემოთ ყვითელი პანელია. მონიშნეთ ელფოსტა, SMS ან ორივე და დააჭირეთ Stripe ინვოისის გაგზავნას '
                  'მძღოლისთვის.', label='ინვოისის გაგზავნა'),
        'მძღოლი იღებს ერთ Stripe-ის გადახდის ბმულს ყველაფერზე, რაც ამ ჯავშანზე ჯერ გადაუხდელია: გზის საფასური და '
        'ჯარიმები ერთად. პანელი აჩვენებს თანხას, ინვოისის გახსნა კი მას ხსნის.',
        dict(text='თუ სტუმარს მოქმედი ბარათი აქვს, შეგიძლიათ ბარათიდან ჩამოჭრათ. გადახდების ჩანართზე ყოველ ჯერ '
                  'გადაუხდელ დღეს აქვს ნარინჯისფერი ისარი — გადახდის ხელახლა ცდა. დააჭირეთ, რომ ბარათიდან '
                  'ჩამოიჭრას.', label='ბარათიდან ჩამოჭრა'),
        dict(text='ჯარიმებისთვის იმავე მენიუში დააჭირეთ ჯარიმების ნახვას. ყოველ ჯერ ჩამოუჭრელ ჯარიმას აქვს ღილაკი '
                  'ბარათიდან ჩამოჭრა.', label='ბარათიდან ჩამოჭრა'),
        'დააჭირეთ და ეს ჯარიმა შემდეგ ჩამოჭრას დაელოდება: სტრიქონში წერია ჩამოჭრა რიგშია. მოქმედი ბარათის გარეშე '
        'პორტალი უარს იტყვის და გეტყვით, რომ ინვოისი გაგზავნოთ.',
        dict(text='როცა Turo ამ გზის საფასურს აგინაზღაურებთ, ღია ინვოისი, რომელიც მათ ითხოვს, თავისით უქმდება. '
                  'თუ Turo მხოლოდ ნაწილს გადაიხდის, მთელი ინვოისი უქმდება: დანარჩენზე ახალი გაგზავნეთ იმავე '
                  'ღილაკით.', label='Turo აგინაზღაურებთ'),
        dict(text='ჯერ კიდევ გადაუხდელია? ამოღების სააგენტოს გადაცემა, იმავე მენიუში. როგორ — აჩვენებს ეპიზოდი 53.',
             label='ამოღების სააგენტოს გადაცემა'),
    ])

# ----------------------------------------------------------------------------------------------- hy
LANGS['hy'] = dict(
    title='Turo-ի ամրագրումներ՝ գանձեք ձեռքով կամ ուղարկեք հաշիվ',
    sub='Turo-ի հյուրից ինքնաբերաբար ոչինչ չի գանձվում և նրան ոչինչ չի ուղարկվում. դուք գանձում եք գործող քարտից '
        'կամ ուղարկում մեկ Stripe հաշիվ',
    lines=[
        dict(text='Turo-ի ամրագրման դեպքում պորտալը երբեք ինքնաբերաբար չի գանձում հյուրի քարտից և ինքնաբերաբար չի '
                  'գրում նրան՝ ոչ ճանապարհավճարների, ոչ տուգանքների համար։ Որոշում եք դուք՝ ձեռքով։',
             label='Turo-ի ամրագրումներ'),
        dict(text='Բացեք Ամրագրումները։ Turo-ի ամրագրման տողի մենյուում սեղմեք Դիտել տուրքերը։',
             label='Դիտել տուրքերը'),
        dict(text='Վերևում դեղին վահանակ է։ Նշեք Էլ. փոստ, SMS կամ երկուսը և սեղմեք Ուղարկել Stripe հաշիվ '
                  'վարորդին։', label='Ուղարկել հաշիվ'),
        'Վարորդը ստանում է Stripe-ի մեկ վճարման հղում այն ամենի համար, ինչ այս ամրագրման վրա դեռ վճարված չէ՝ '
        'ճանապարհավճարներն ու տուգանքները միասին։ Վահանակը ցույց է տալիս գումարը, իսկ Բացել հաշիվը բացում է այն։',
        dict(text='Եթե հյուրն ունի գործող քարտ, կարող եք փոխարենը գանձել քարտից։ Վճարումներ ներդիրում դեռ '
                  'չվճարված յուրաքանչյուր օր ունի նարնջագույն սլաք՝ Կրկնել վճարումը։ Սեղմեք այն՝ քարտից '
                  'գանձելու համար։', label='Գանձել քարտից'),
        dict(text='Տուգանքների համար նույն մենյուում սեղմեք Դիտել խախտումները։ Դեռ չգանձված յուրաքանչյուր '
                  'տուգանք ունի Գանձել քարտից կոճակը։', label='Գանձել քարտից'),
        'Սեղմեք այն, և այդ տուգանքը սպասում է հաջորդ գանձմանը՝ տողում գրված է Գանձումը հերթում է։ Գործող քարտի '
        'բացակայության դեպքում պորտալը մերժում է և խորհուրդ տալիս փոխարենը հաշիվ ուղարկել։',
        dict(text='Երբ Turo-ն ձեզ փոխհատուցում է այդ ճանապարհավճարները, դրանք պահանջող բաց հաշիվը ինքնաբերաբար '
                  'չեղարկվում է։ Եթե Turo-ն վճարում է միայն մի մասը, չեղարկվում է ամբողջ հաշիվը՝ մնացածի համար '
                  'ուղարկեք նորը նույն կոճակով։', label='Turo-ն փոխհատուցում է'),
        dict(text='Դեռ չի՞ վճարվել։ Փոխանցել պարտքերի հավաքագրման՝ նույն մենյուում։ Ինչպես՝ ցույց է տալիս '
                  'դրվագ 53-ը։', label='Փոխանցել պարտքերի հավաքագրման'),
    ])

# ----------------------------------------------------------------------------------------------- fa
LANGS['fa'] = dict(
    title='رزروهای Turo: دستی کسر کنید یا صورتحساب بفرستید',
    sub='از مهمان Turo خودبه‌خود چیزی کسر نمی‌شود و برایش چیزی فرستاده نمی‌شود: شما از کارت معتبر کسر می‌کنید یا '
        'یک صورتحساب Stripe می‌فرستید',
    lines=[
        dict(text='در رزرو Turo، پورتال هرگز خودبه‌خود از کارت مهمان کسر نمی‌کند و خودبه‌خود به او پیام نمی‌دهد؛ نه '
                  'برای عوارض و نه برای جریمه‌ها. تصمیم با شماست، به‌صورت دستی.', label='رزروهای Turo'),
        dict(text='رزروها را باز کنید. در منوی ردیف رزرو Turo، مشاهده عوارض را بزنید.', label='مشاهده عوارض'),
        dict(text='در بالا یک پنل زرد هست. ایمیل، پیامک یا هر دو را علامت بزنید و ارسال صورتحساب Stripe به راننده '
                  'را بزنید.', label='ارسال صورتحساب'),
        'راننده یک لینک پرداخت Stripe برای همهٔ آنچه در این رزرو هنوز پرداخت نشده می‌گیرد: عوارض و جریمه‌ها با هم. '
        'پنل مبلغ را نشان می‌دهد و باز کردن صورتحساب آن را باز می‌کند.',
        dict(text='اگر مهمان کارت معتبر دارد، می‌توانید به‌جای آن از کارت کسر کنید. در زبانهٔ پرداخت‌ها، هر روزی که '
                  'هنوز پرداخت نشده یک فلش نارنجی دارد: تلاش مجدد پرداخت. برای کسر از کارت آن را بزنید.',
             label='کسر از کارت'),
        dict(text='برای جریمه‌ها، در همان منوی ردیف مشاهده تخلفات را بزنید. هر جریمه‌ای که هنوز کسر نشده دکمهٔ '
                  'کسر از کارت دارد.', label='کسر از کارت'),
        'آن را بزنید تا آن جریمه منتظر نوبت بعدی کسر بماند: در ردیف نوشته می‌شود کسر در صف. بدون کارت معتبر، '
        'پورتال نمی‌پذیرد و می‌گوید به‌جای آن صورتحساب بفرستید.',
        dict(text='وقتی Turo این عوارض را به شما بازپرداخت کند، صورتحساب بازی که آن‌ها را مطالبه می‌کند خودبه‌خود '
                  'باطل می‌شود. اگر Turo فقط بخشی را بپردازد، کل صورتحساب باطل می‌شود: برای باقی‌مانده با همان دکمه '
                  'صورتحساب تازه بفرستید.', label='بازپرداخت Turo'),
        dict(text='هنوز پرداخت نشده؟ ارجاع به شرکت وصول مطالبات، در همان منوی ردیف. قسمت ۵۳ روشش را نشان می‌دهد.',
             say='هنوز پرداخت نشده؟ ارجاع به شرکت وصول مطالبات، در همان منوی ردیف. قسمت پنجاه و سه روشش را نشان '
                 'می‌دهد.', label='ارجاع به وصول مطالبات'),
    ])

# ----------------------------------------------------------------------------------------------- ur
LANGS['ur'] = dict(
    title='Turo بکنگز: ہاتھ سے وصول کریں یا انوائس بھیجیں',
    sub='Turo مہمان سے خود بخود کچھ وصول نہیں ہوتا اور اسے کچھ نہیں بھیجا جاتا: آپ درست کارڈ سے وصول کرتے ہیں یا '
        'ایک Stripe انوائس بھیجتے ہیں',
    lines=[
        dict(text='Turo بکنگ پر پورٹل کبھی خود بخود مہمان کے کارڈ سے وصول نہیں کرتا اور نہ خود بخود اسے پیغام '
                  'بھیجتا ہے، نہ ٹول کے لیے نہ جرمانوں کے لیے۔ فیصلہ آپ کرتے ہیں، ہاتھ سے۔', label='Turo بکنگز'),
        dict(text='بکنگز کھولیں۔ Turo بکنگ کی قطار کے مینو میں ٹول دیکھیں دبائیں۔', label='ٹول دیکھیں'),
        dict(text='اوپر ایک پیلا پینل ہے۔ ای میل، SMS یا دونوں پر نشان لگائیں اور ڈرائیور کو Stripe انوائس بھیجیں '
                  'دبائیں۔', label='انوائس بھیجیں'),
        'ڈرائیور کو اس بکنگ پر ابھی تک بغیر ادائیگی کی ہر چیز کے لیے ایک Stripe ادائیگی لنک ملتا ہے: ٹول اور '
        'جرمانے ایک ساتھ۔ پینل رقم دکھاتا ہے، اور انوائس کھولیں اسے کھولتا ہے۔',
        dict(text='اگر مہمان کے پاس درست کارڈ ہے تو آپ اس کی بجائے کارڈ سے وصول کر سکتے ہیں۔ ادائیگیاں ٹیب میں ہر '
                  'بغیر ادائیگی والے دن پر ایک نارنجی تیر ہے: ادائیگی دوبارہ کریں۔ کارڈ سے وصول کرنے کے لیے اسے '
                  'دبائیں۔', label='کارڈ سے وصول کریں'),
        dict(text='جرمانوں کے لیے اسی قطار کے مینو میں خلاف ورزیاں دیکھیں دبائیں۔ ہر ابھی تک وصول نہ ہونے والے '
                  'جرمانے پر کارڈ سے وصول کریں کا بٹن ہے۔', label='کارڈ سے وصول کریں'),
        'اسے دبائیں، اور وہ جرمانہ اگلی وصولی کا انتظار کرتا ہے: قطار میں وصولی قطار میں لکھا آتا ہے۔ درست کارڈ نہ '
        'ہو تو پورٹل انکار کرتا ہے اور اس کی بجائے انوائس بھیجنے کو کہتا ہے۔',
        dict(text='جب Turo آپ کو یہ ٹول واپس ادا کرتا ہے تو انہیں وصول کرنے والی کھلی انوائس خود بخود منسوخ ہو جاتی '
                  'ہے۔ اگر Turo صرف کچھ حصہ ادا کرے تو پوری انوائس منسوخ ہو جاتی ہے: باقی کے لیے اسی بٹن سے نئی '
                  'انوائس بھیجیں۔', label='Turo واپس ادا کرتا ہے'),
        dict(text='ابھی تک ادائیگی نہیں ہوئی؟ وصولی ایجنسی کو بھیجیں، اسی قطار کے مینو میں۔ قسط 53 طریقہ دکھاتی ہے۔',
             say='ابھی تک ادائیگی نہیں ہوئی؟ وصولی ایجنسی کو بھیجیں، اسی قطار کے مینو میں۔ قسط تریپن طریقہ دکھاتی '
                 'ہے۔', label='وصولی ایجنسی کو بھیجیں'),
    ])
