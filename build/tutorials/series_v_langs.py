# -*- coding: utf-8 -*-
"""Episode 59 in the other series languages: tr, uk, uz, ka, hy, fa, ur.

One entry per beat of series_v.EP59, in the same order. A string is the subtitle and the narration; a dict adds
'label' (the caption of a beat that names its own in English) and 'say' where the voice should read differently.
Button and menu names are the portal's own, from aegis-owner-web origin/main src/locales/<lang>/common.json
(nav.bookings, bookingsPage.bookingInfo / editReservation / changeCar / cancelBooking / extendBooking /
completeEarly / toolbarDeposit / reopenBooking, bookingInsurance.add / holderOwner / holderRenter / certPhoto /
certUpload / certPhone).
"""

LANGS = {}

# ----------------------------------------------------------------------------------------------- tr
LANGS['tr'] = dict(
    title='Rezervasyon bilgisi: işlemler ve rezervasyon sigortası',
    sub='Düğmeler rezervasyona göre değişir; sigorta kartı sizin için okunur ve araç ve kişilerle karşılaştırılır',
    lines=[
        dict(text='Rezervasyonlar bölümünü açın. Bir rezervasyonun satır menüsünde Rezervasyon bilgisi\'ne basın.',
             label='Rezervasyon bilgisi'),
        'Başlığın altındaki düğmeler bu rezervasyonla şu anda ne yapabileceğinizi gösterir. Başlamadan önce: '
        'tarihleri düzenleyin, aracı değiştirin veya iptal edin.',
        'Sürerken: uzatın, aracı değiştirin veya erken bitirin.',
        dict(text='Bittikten sonra: hasar için depozitonun bir kısmını tutun veya iade edin, ya da rezervasyonu yeni '
                  'bir bitiş tarihiyle yeniden açın.', label='Düğmeler rezervasyona göre değişir'),
        dict(text='Bir rezervasyonun sigortasını kaydetmek için Sigorta ekle\'ye basın.', label='Sigorta ekle'),
        'Önce poliçenin kime ait olduğunu söyleyin: bu araç için sizin poliçeniz mi, yoksa kiracının kendi poliçesi mi.',
        'Sonra sigorta kartının fotoğrafını çekin, bir fotoğraf veya PDF yükleyin ya da Telefondan\'a basın.',
        dict(text='Kart sizin için okunur: sigorta şirketi, poliçe numarası ve tarihler kendiliğinden dolar. '
                  'Kontrol edin.', label='Sizin için okunur'),
        'Sonra rezervasyonla karşılaştırılır. Burada poliçenin başka bir araca ait olduğu ve sigortalının siz '
        'değil kiracı olduğu yazıyor.',
        dict(text='Doğru: bu, kiracının kendi aracı için kendi poliçesi. Kiracının kendi poliçesi\'ni seçin, '
                  'uyarılar kaybolur.', label='Poliçe kimin?'),
        'Bir uyarı sizi asla durdurmaz. Yine de kaydedebilirsiniz ve uyarı poliçeyle birlikte saklanır.',
        dict(text='Bilgisayarda Telefondan bir kod gösterir. Telefonunuzla okutun, fotoğrafı orada çekin; alanlar '
                  'burada dolar.', label='Telefondan'),
        dict(text='Kaydettikten sonra poliçe kime ait olduğunu ve kartta ne yazdığını gösterir: sigortalı, araç, '
                  'VIN ve tarihler.', label='Poliçeyle saklanır'),
    ])

# ----------------------------------------------------------------------------------------------- uk
LANGS['uk'] = dict(
    title='Інформація про бронювання: дії з бронюванням і його страховка',
    sub='Кнопки залежать від стадії бронювання; страхову картку прочитають за вас і звірять із машиною та людьми',
    lines=[
        dict(text='Відкрийте Бронювання. У меню рядка бронювання натисніть Інформація про бронювання.',
             label='Інформація про бронювання'),
        'Кнопки під заголовком показують, що можна зробити з цим бронюванням зараз. До початку: змінити дати, '
        'змінити машину або скасувати.',
        'Під час оренди: продовжити, змінити машину або завершити раніше.',
        dict(text='Після закінчення: утримати частину депозиту за пошкодження або повернути його, чи відкрити '
                  'бронювання знову з новою датою закінчення.', label='Кнопки йдуть за бронюванням'),
        dict(text='Щоб записати страховку бронювання, натисніть Додати страховку.', label='Додати страховку'),
        'Спершу вкажіть, чий це поліс: ваш поліс на цю машину чи особистий поліс орендаря.',
        'Потім сфотографуйте страхову картку, завантажте фото або PDF, або натисніть З телефона.',
        dict(text='Картку прочитають за вас: страхова компанія, номер поліса і дати заповнюються самі. '
                  'Перевірте їх.', label='Читається за вас'),
        'Потім її звіряють із бронюванням. Тут сказано, що поліс на іншу машину, а застрахований — орендар, '
        'а не ви.',
        dict(text='Так і є: це особистий поліс орендаря на його власну машину. Оберіть Особистий поліс орендаря, '
                  'і попередження зникнуть.', label='Чий поліс?'),
        'Попередження ніколи вас не зупиняє. Ви все одно можете зберегти, і воно залишиться з полісом.',
        dict(text='На комп\'ютері З телефона показує код. Відскануйте його телефоном, зробіть фото там, і поля '
                  'заповняться тут.', label='З телефона'),
        dict(text='Після збереження поліс показує, чий він і що було на картці: застрахований, машина, VIN і дати.',
             say='Після збереження поліс показує, чий він і що було на картці: застрахований, машина, '
                 'ідентифікаційний номер і дати.', label='Зберігається з полісом'),
    ])

# ----------------------------------------------------------------------------------------------- uz
LANGS['uz'] = dict(
    title="Bron ma'lumotlari: bron bilan amallar va sug'urta",
    sub='Tugmalar bronga qarab o\'zgaradi; sug\'urta kartasi siz uchun o\'qiladi va mashina hamda odamlar bilan solishtiriladi',
    lines=[
        dict(text='Bronlar bo\'limini oching. Bron qatori menyusida Bron ma\'lumotlari tugmasini bosing.',
             label='Bron ma\'lumotlari'),
        'Sarlavha ostidagi tugmalar hozir bu bron bilan nima qilish mumkinligini ko\'rsatadi. Boshlanishidan '
        'oldin: sanalarni o\'zgartirish, mashinani almashtirish yoki bekor qilish.',
        'Davom etayotganda: uzaytirish, mashinani almashtirish yoki muddatidan oldin yakunlash.',
        dict(text='Tugagandan keyin: zarar uchun depozitning bir qismini ushlab qolish yoki qaytarish, yoki bronni '
                  'yangi tugash sanasi bilan qayta ochish.', label='Tugmalar bronga ergashadi'),
        dict(text='Bron sug\'urtasini yozish uchun Sug\'urta qo\'shish tugmasini bosing.', label='Sug\'urta qo\'shish'),
        'Avval polis kimniki ekanini ayting: bu mashina uchun sizning polisingiz yoki ijarachining o\'z polisi.',
        'So\'ng sug\'urta kartasini suratga oling, rasm yoki PDF yuklang yoki Telefondan tugmasini bosing.',
        dict(text='Karta siz uchun o\'qiladi: sug\'urta kompaniyasi, polis raqami va sanalar o\'zi to\'ladi. '
                  'Ularni tekshiring.', label='Siz uchun o\'qiladi'),
        'Keyin u bron bilan solishtiriladi. Bu yerda polis boshqa mashina uchun ekani va sug\'urtalangan siz emas, '
        'ijarachi ekani aytilgan.',
        dict(text='To\'g\'ri: bu ijarachining o\'z mashinasi uchun o\'z polisi. Ijarachining o\'z polisi ni tanlang, '
                  'ogohlantirishlar yo\'qoladi.', label='Polis kimniki?'),
        'Ogohlantirish sizni hech qachon to\'xtatmaydi. Baribir saqlashingiz mumkin, u polis bilan birga saqlanadi.',
        dict(text='Kompyuterda Telefondan kod ko\'rsatadi. Uni telefon bilan skanerlang, u yerda suratga oling, '
                  'maydonlar shu yerda to\'ladi.', label='Telefondan'),
        dict(text='Saqlagandan keyin polis kimniki ekanini va kartada nima yozilganini ko\'rsatadi: sug\'urtalangan, '
                  'mashina, VIN va sanalar.', label='Polis bilan saqlanadi'),
    ])

# ----------------------------------------------------------------------------------------------- ka
LANGS['ka'] = dict(
    title='ჯავშნის ინფორმაცია: მოქმედებები ჯავშანზე და მისი დაზღვევა',
    sub='ღილაკები ჯავშნის ეტაპს მიჰყვება; სადაზღვევო ბარათი თქვენთვის იკითხება და მანქანასა და ადამიანებს ედარება',
    lines=[
        dict(text='გახსენით ჯავშნები. ჯავშნის სტრიქონის მენიუში დააჭირეთ ჯავშნის ინფორმაციას.',
             label='ჯავშნის ინფორმაცია'),
        'სათაურის ქვემოთ ღილაკები აჩვენებს, რა შეგიძლიათ გააკეთოთ ამ ჯავშანთან ახლა. დაწყებამდე: თარიღების '
        'შეცვლა, მანქანის შეცვლა ან გაუქმება.',
        'მიმდინარეობისას: გახანგრძლივება, მანქანის შეცვლა ან ვადამდე დასრულება.',
        dict(text='დასრულების შემდეგ: დეპოზიტის ნაწილის დაკავება ზარალისთვის ან დაბრუნება, ან ჯავშნის ხელახლა '
                  'გახსნა ახალი დასრულების თარიღით.', label='ღილაკები ჯავშანს მიჰყვება'),
        dict(text='ჯავშნის დაზღვევის ჩასაწერად დააჭირეთ დაზღვევის დამატებას.', label='დაზღვევის დამატება'),
        'ჯერ მიუთითეთ, ვისია პოლისი: თქვენი პოლისი ამ მანქანაზე თუ მოიჯარის საკუთარი პოლისი.',
        'შემდეგ გადაიღეთ სადაზღვევო ბარათი, ატვირთეთ ფოტო ან PDF, ან დააჭირეთ ტელეფონიდან.',
        dict(text='ბარათი თქვენთვის იკითხება: სადაზღვევო კომპანია, პოლისის ნომერი და თარიღები თავად ივსება. '
                  'შეამოწმეთ ისინი.', label='თქვენთვის იკითხება'),
        'შემდეგ ის ჯავშანს ედარება. აქ წერია, რომ პოლისი სხვა მანქანაზეა, და დაზღვეული მოიჯარეა და არა თქვენ.',
        dict(text='ასეა: ეს მოიჯარის საკუთარი პოლისია მის საკუთარ მანქანაზე. აირჩიეთ მოიჯარის საკუთარი პოლისი '
                  'და გაფრთხილებები გაქრება.', label='ვისი პოლისია?'),
        'გაფრთხილება არასოდეს გაჩერებთ. მაინც შეგიძლიათ შენახვა და ის პოლისთან ერთად ინახება.',
        dict(text='კომპიუტერზე ტელეფონიდან კოდს აჩვენებს. დაასკანერეთ ტელეფონით, იქ გადაიღეთ ფოტო და ველები აქ '
                  'შეივსება.', label='ტელეფონიდან'),
        dict(text='შენახვის შემდეგ პოლისი აჩვენებს, ვისია და რა ეწერა ბარათზე: დაზღვეული, მანქანა, VIN და '
                  'თარიღები.', label='ინახება პოლისთან'),
    ])

# ----------------------------------------------------------------------------------------------- hy
LANGS['hy'] = dict(
    title='Ամրագրման տեղեկություն՝ գործողություններ և ապահովագրություն',
    sub='Կոճակները հետևում են ամրագրմանը, ապահովագրական քարտը կարդացվում է ձեզ համար և համեմատվում մեքենայի ու մարդկանց հետ',
    lines=[
        dict(text='Բացեք Ամրագրումները։ Ամրագրման տողի մենյուում սեղմեք Ամրագրման տեղեկություն։',
             label='Ամրագրման տեղեկություն'),
        'Վերնագրի տակի կոճակները ցույց են տալիս, թե ինչ կարող եք անել այս ամրագրման հետ հիմա։ Սկսվելուց առաջ՝ '
        'փոխել ամսաթվերը, փոխել մեքենան կամ չեղարկել։',
        'Ընթացքում՝ երկարաձգել, փոխել մեքենան կամ ավարտել վաղ։',
        dict(text='Ավարտից հետո՝ պահել ավանդի մի մասը վնասի համար կամ վերադարձնել այն, կամ վերաբացել ամրագրումը '
                  'նոր ավարտի ամսաթվով։', label='Կոճակները հետևում են ամրագրմանը'),
        dict(text='Ամրագրման ապահովագրությունը գրանցելու համար սեղմեք Ավելացնել ապահովագրություն։',
             label='Ավելացնել ապահովագրություն'),
        'Նախ նշեք, թե ում պոլիսն է՝ ձեր պոլիսը այս մեքենայի համար, թե վարձակալի սեփական պոլիսը։',
        'Այնուհետև լուսանկարեք ապահովագրական քարտը, վերբեռնեք լուսանկար կամ PDF, կամ սեղմեք Հեռախոսից։',
        dict(text='Քարտը կարդացվում է ձեզ համար՝ ապահովագրական ընկերությունը, պոլիսի համարը և ամսաթվերը լրացվում '
                  'են ինքնաբերաբար։ Ստուգեք դրանք։', label='Կարդացվում է ձեզ համար'),
        'Այնուհետև այն համեմատվում է ամրագրման հետ։ Այստեղ ասվում է, որ պոլիսը այլ մեքենայի համար է, և '
        'ապահովագրվածը վարձակալն է, ոչ թե դուք։',
        dict(text='Ճիշտ է՝ սա վարձակալի սեփական պոլիսն է իր մեքենայի համար։ Ընտրեք Վարձակալի սեփական պոլիսը, և '
                  'զգուշացումները կվերանան։', label='Ո՞ւմ պոլիսն է'),
        'Զգուշացումը երբեք չի կանգնեցնում ձեզ։ Կարող եք այնուամենայնիվ պահպանել, և այն պահվում է պոլիսի հետ։',
        dict(text='Համակարգչում Հեռախոսից-ը ցույց է տալիս կոդ։ Սկանավորեք այն հեռախոսով, լուսանկարեք այնտեղ, և '
                  'դաշտերը կլրացվեն այստեղ։', label='Հեռախոսից'),
        dict(text='Պահպանելուց հետո պոլիսը ցույց է տալիս, թե ումն է և ինչ էր գրված քարտում՝ ապահովագրվածը, '
                  'մեքենան, VIN-ը և ամսաթվերը։', label='Պահվում է պոլիսի հետ'),
    ])

# ----------------------------------------------------------------------------------------------- fa
LANGS['fa'] = dict(
    title='اطلاعات رزرو: کار با رزرو و ثبت بیمه آن',
    sub='دکمه‌ها همراه مرحله رزرو تغییر می‌کنند؛ کارت بیمه برای شما خوانده و با خودرو و افراد مقایسه می‌شود',
    lines=[
        dict(text='رزروها را باز کنید. در منوی ردیف یک رزرو، روی اطلاعات رزرو بزنید.', label='اطلاعات رزرو'),
        'دکمه‌های زیر عنوان نشان می‌دهند اکنون با این رزرو چه کاری می‌توانید بکنید. پیش از شروع: تغییر تاریخ‌ها، '
        'تغییر خودرو یا لغو.',
        'در طول اجاره: تمدید، تغییر خودرو یا پایان زودهنگام.',
        dict(text='پس از پایان: نگه داشتن بخشی از ودیعه برای خسارت یا بازگرداندن آن، یا بازگشایی رزرو با تاریخ '
                  'پایان جدید.', label='دکمه‌ها همراه رزرو تغییر می‌کنند'),
        dict(text='برای ثبت بیمه یک رزرو، روی افزودن بیمه بزنید.', label='افزودن بیمه'),
        'ابتدا بگویید بیمه‌نامه متعلق به کیست: بیمه‌نامه شما برای این خودرو، یا بیمه‌نامه شخصی مستأجر.',
        'سپس از کارت بیمه عکس بگیرید، عکس یا PDF بارگذاری کنید، یا روی از تلفن بزنید.',
        dict(text='کارت برای شما خوانده می‌شود: شرکت بیمه، شماره بیمه‌نامه و تاریخ‌ها خودکار پر می‌شوند. آن‌ها '
                  'را بررسی کنید.', label='برای شما خوانده می‌شود'),
        'سپس با رزرو مقایسه می‌شود. اینجا آمده که بیمه‌نامه برای خودروی دیگری است و بیمه‌شده مستأجر است، نه شما.',
        dict(text='درست است: این بیمه‌نامه شخصی مستأجر برای خودروی خود اوست. بیمه‌نامه شخصی مستأجر را انتخاب '
                  'کنید تا هشدارها برطرف شوند.', label='بیمه‌نامه متعلق به کیست؟'),
        'هشدار هرگز شما را متوقف نمی‌کند. باز هم می‌توانید ذخیره کنید و همراه بیمه‌نامه نگه داشته می‌شود.',
        dict(text='در رایانه، از تلفن یک کد نشان می‌دهد. آن را با تلفن اسکن کنید، همان‌جا عکس بگیرید و فیلدها '
                  'اینجا پر می‌شوند.', label='از تلفن'),
        dict(text='پس از ذخیره، بیمه‌نامه نشان می‌دهد متعلق به کیست و روی کارت چه نوشته بود: بیمه‌شده، خودرو، '
                  'VIN و تاریخ‌ها.', label='همراه بیمه‌نامه نگه داشته می‌شود'),
    ])

# ----------------------------------------------------------------------------------------------- ur
LANGS['ur'] = dict(
    title='بکنگ کی معلومات: بکنگ پر کارروائی کریں اور اس کی انشورنس درج کریں',
    sub='بٹن بکنگ کے مرحلے کے ساتھ بدلتے ہیں؛ انشورنس کارڈ آپ کے لیے پڑھا جاتا ہے اور گاڑی اور لوگوں سے ملایا جاتا ہے',
    lines=[
        dict(text='بکنگز کھولیں۔ کسی بکنگ کی قطار کے مینو میں بکنگ کی معلومات دبائیں۔', label='بکنگ کی معلومات'),
        'عنوان کے نیچے بٹن دکھاتے ہیں کہ اس وقت آپ اس بکنگ کے ساتھ کیا کر سکتے ہیں۔ شروع ہونے سے پہلے: تاریخیں '
        'بدلیں، گاڑی بدلیں یا منسوخ کریں۔',
        'جاری رہنے کے دوران: توسیع کریں، گاڑی بدلیں یا جلد ختم کریں۔',
        dict(text='ختم ہونے کے بعد: نقصان کے لیے ڈپازٹ کا کچھ حصہ رکھیں یا واپس کریں، یا نئی اختتامی تاریخ کے ساتھ '
                  'بکنگ دوبارہ کھولیں۔', label='بٹن بکنگ کے ساتھ چلتے ہیں'),
        dict(text='کسی بکنگ کی انشورنس درج کرنے کے لیے انشورنس شامل کریں دبائیں۔', label='انشورنس شامل کریں'),
        'پہلے بتائیں کہ پالیسی کس کی ہے: اس گاڑی پر آپ کی پالیسی، یا کرایہ دار کی اپنی پالیسی۔',
        'پھر انشورنس کارڈ کی تصویر لیں، تصویر یا PDF اپ لوڈ کریں، یا فون سے دبائیں۔',
        dict(text='کارڈ آپ کے لیے پڑھا جاتا ہے: انشورنس کمپنی، پالیسی نمبر اور تاریخیں خود بخود بھر جاتی ہیں۔ '
                  'انہیں چیک کریں۔', label='آپ کے لیے پڑھا جاتا ہے'),
        'پھر اسے بکنگ سے ملایا جاتا ہے۔ یہاں لکھا ہے کہ پالیسی کسی دوسری گاڑی کی ہے، اور بیمہ شدہ کرایہ دار ہے، آپ '
        'نہیں۔',
        dict(text='یہ درست ہے: یہ کرایہ دار کی اپنی گاڑی پر اس کی اپنی پالیسی ہے۔ کرایہ دار کی اپنی پالیسی منتخب '
                  'کریں، انتباہات ختم ہو جائیں گے۔', label='پالیسی کس کی ہے؟'),
        'انتباہ آپ کو کبھی نہیں روکتا۔ آپ پھر بھی محفوظ کر سکتے ہیں، اور یہ پالیسی کے ساتھ محفوظ رہتا ہے۔',
        dict(text='کمپیوٹر پر فون سے ایک کوڈ دکھاتا ہے۔ اسے فون سے اسکین کریں، وہاں تصویر لیں، اور فیلڈز یہاں بھر '
                  'جائیں گی۔', label='فون سے'),
        dict(text='محفوظ کرنے کے بعد پالیسی دکھاتی ہے کہ کس کی ہے اور کارڈ پر کیا لکھا تھا: بیمہ شدہ، گاڑی، VIN اور '
                  'تاریخیں۔', label='پالیسی کے ساتھ محفوظ'),
    ])
