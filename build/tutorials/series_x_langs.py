# -*- coding: utf-8 -*-
"""Episode 61 in the other series languages: tr, uk, uz, ka, hy, fa, ur.

One entry per beat of series_x.EP61, in the same order. A string is the subtitle and the narration; a dict adds
'label' (the caption of a beat that names its own in English). Button names are the portal's own, from
aegis-owner-web origin/main src/locales/<lang>/common.json (tollTransactions.paperBill, tollBill.takePhoto /
uploadFiles / phone.open / pagesMode / readPages, common.close).
"""

LANGS = {}

LANGS['tr'] = {
    "title": "Kâğıt geçiş ekstreleri: yükle, geçişler okunsun",
    "sub": "Kâğıt ekstre ya da geçiş faturası: PDF'i veya fotoğrafı yükle, her geçiş doğru araca işlensin",
    "lines": [
        {
            "text": "Her geçiş kurumu aylık ekstre gönderir. Bazı faturalar da kâğıt gelir. Bunları elle yazmana gerek yok. Geçiş Ücreti İşlemleri sayfasını aç ve “Kâğıt geçiş ücreti faturası” düğmesine bas.",
            "label": "Kâğıt geçiş ücreti faturası"
        },
        "PDF'i ya da taramayı yüklemek için “Fotoğraf veya PDF yükle” düğmesine bas. Ya da bilgisayarın kamerasıyla “Faturanın fotoğrafını çek” düğmesine bas.",
        {
            "text": "Ya da “Fotoğrafı telefonla çek (QR kodu)” düğmesine bas. Kodu telefonunun kamerasıyla tara. Faturayı orada fotoğrafla. Kayıt burada, bilgisayarda saklanır.",
            "label": "Telefondan"
        },
        {
            "text": "Kâğıt faturan birkaç sayfa mı? “Bunlar tek bir faturanın sayfaları” kutusunu işaretle. Her sayfayı ekle, en fazla on sayfa. Sonra “Faturayı oku ve kaydet” düğmesine bas.",
            "label": "Birkaç sayfa"
        },
        {
            "text": "Fatura sunucuda okunur. Uzun bir ekstre biraz sürer. İstersen bu pencereyi kapatabilirsin. İş bitince geçişler sayfada görünür.",
            "label": "Sunucuda okunur"
        },
        {
            "text": "Kurumun kendi eklentisi her geçişi okur: tarih, saat, etiket ya da plaka, geçiş noktası ve tutar. Her geçiş, o etiketi ya da plakayı taşıyan aracın kaydına işlenir.",
            "label": "Her geçiş okunur"
        },
        {
            "text": "Kurum hesabından zaten yüklenmiş bir geçiş iki kez eklenmez. Burada on yeni geçiş kaydedildi. İki geçiş de zaten kayıtlıydı. Ödemeler ve hesap ücretleri alınmaz.",
            "label": "Çift kayıt yok"
        },
        {
            "text": "“Kapat” düğmesine bas. Sayfa artık ekstrenin tarihlerini gösterir. Geçişler de araçlarının üzerinde.",
            "label": "Araçlarında"
        },
        {
            "text": "Şu kurumların ekstreleriyle çalışır: her eyaletteki E-ZPass, SunPass, I-PASS, FasTrak, The Toll Roads, HCTRA, NTTA, ExpressToll, Peach Pass, PikePass ve daha fazlası.",
            "label": "Birçok kurum"
        }
    ]
}

LANGS['uk'] = {
    "title": "Паперові виписки: завантажте — і толи прочитано",
    "sub": "Виписка чи рахунок за толи на папері: завантажте PDF або фото — і кожен тол потрапить на правильне авто",
    "lines": [
        {
            "text": "Кожне агентство щомісяця надсилає виписку, а деякі рахунки приходять на папері. Вводити їх вручну не треба. Відкрийте Платні транзакції й натисніть Паперовий рахунок за толи.",
            "label": "Паперовий рахунок за толи"
        },
        "Натисніть Завантажити фото або PDF і додайте PDF чи скан. Або натисніть Сфотографувати рахунок і зніміть рахунок камерою комп'ютера.",
        {
            "text": "Або натисніть Сфотографувати телефоном (QR-код). Наведіть камеру телефона на код і сфотографуйте рахунок там. Фото збережеться тут, на комп'ютері.",
            "label": "З телефона"
        },
        {
            "text": "Паперовий рахунок має кілька сторінок? Поставте позначку Це сторінки одного рахунку, додайте всі сторінки, до десяти, і натисніть Прочитати й зберегти рахунок.",
            "label": "Кілька сторінок"
        },
        {
            "text": "Рахунок читається на сервері. Довга виписка читається певний час, тож можете закрити це вікно. Коли все буде готово, толи з'являться на сторінці.",
            "label": "Читається на сервері"
        },
        {
            "text": "Модуль агентства читає кожен тол: дату, час, транспондер або номер, пункт оплати й суму. Кожен тол зберігається на авто, до якого належить цей транспондер або номер.",
            "label": "Кожен тол прочитано"
        },
        {
            "text": "Тол, який уже завантажено з акаунта агентства, удруге не додається. Тут десять нових толів збережено, а два вже були записані. Платежі й комісії за акаунт не враховуються.",
            "label": "Без дублів"
        },
        {
            "text": "Закрийте вікно кнопкою Закрити. Тепер на сторінці видно дати виписки, а її толи — на ваших авто.",
            "label": "На ваших авто"
        },
        {
            "text": "Це працює з виписками E-ZPass в усіх штатах, SunPass, I-PASS, FasTrak, The Toll Roads, HCTRA, NTTA, ExpressToll, Peach Pass, PikePass та інших.",
            "label": "Багато агентств"
        }
    ]
}

LANGS['uz'] = {
    "title": "Qog'oz ko'chirmalar: yuklang, yo'l to'lovlari o'qiladi",
    "sub": "Qog'ozdagi ko'chirma yoki yo'l to'lovi hisobi: PDF yoki rasmni yuklang, har bir to'lov o'z mashinasiga tushadi",
    "lines": [
        {
            "text": "Har bir yo'l to'lovi agentligi oyiga bir marta ko'chirma yuboradi. Ba'zi hisoblar qog'ozda keladi. Ularni qo'lda yozish shart emas. Yo'l to'lovi tranzaksiyalari bo'limini oching va Qog'oz yo'l to'lovi hisobi tugmasini bosing.",
            "label": "Qog'oz yo'l to'lovi hisobi"
        },
        "PDF yoki skaner faylini yuklang: Rasm yoki PDF yuklash. Yoki kompyuter kamerasi bilan suratga oling: Hisobni suratga olish.",
        {
            "text": "Yoki Telefon bilan suratga olish (QR kod) tugmasini bosing. Kodni telefon kamerasi bilan skanerlang va hisobni o'sha yerda suratga oling. Surat shu kompyuterda saqlanadi.",
            "label": "Telefondan"
        },
        {
            "text": "Qog'oz hisob bir necha sahifalimi? Bular bitta hisobning sahifalari degan belgini qo'ying. Har bir sahifani qo'shing, o'ntagacha. Keyin Hisobni o'qish va saqlash tugmasini bosing.",
            "label": "Bir nechta sahifa"
        },
        {
            "text": "Hisob serverda o'qiladi. Uzun ko'chirma biroz vaqt oladi. Shuning uchun bu oynani yopishingiz mumkin. Tayyor bo'lganda, to'lovlar sahifada chiqadi.",
            "label": "Serverda o'qiladi"
        },
        {
            "text": "Agentlikning maxsus plagini har bir yo'l to'lovini o'qiydi: sana, vaqt, transponder yoki davlat raqami, to'lov joyi va summa. Har bir to'lov shu transponder yoki raqam o'rnatilgan mashinaga saqlanadi.",
            "label": "Har bir to'lov o'qiladi"
        },
        {
            "text": "Agentlik hisobidan allaqachon yuklangan to'lov ikki marta qo'shilmaydi. Bu yerda o'nta yangi to'lov saqlandi, ikkitasi esa avvaldan bor edi. To'lovlar va hisob komissiyalari qo'shilmaydi.",
            "label": "Ikki marta emas"
        },
        {
            "text": "Yopish tugmasini bosing. Sahifada endi ko'chirmaning sanalari va mashinalaringizdagi to'lovlar ko'rinadi.",
            "label": "Mashinalaringizda"
        },
        {
            "text": "Bu E-ZPass ko'chirmalari bilan ishlaydi, barcha shtatlarda. Shuningdek SunPass, I-PASS, FasTrak, The Toll Roads, HCTRA, NTTA, ExpressToll, Peach Pass, PikePass va boshqalar bilan ham.",
            "label": "Ko'p agentliklar"
        }
    ]
}

LANGS['ka'] = {
    "title": "ქაღალდის ამონაწერები: ატვირთეთ და გადასახადები იკითხება",
    "sub": "ქაღალდის ამონაწერი ან საგზაო ანგარიში: ატვირთეთ PDF ან ფოტო და ყველა გადასახადი სწორ მანქანაზე აღმოჩნდება",
    "lines": [
        {
            "text": "ყველა საგზაო სააგენტო ყოველთვიან ამონაწერს გზავნის, ზოგი ანგარიში კი ქაღალდით მოდის. ხელით ჩაწერა არ გჭირდებათ. გახსენით საგზაო ტრანზაქციები და დააჭირეთ ღილაკს „ქაღალდის საგზაო ანგარიში“.",
            "label": "ქაღალდის საგზაო ანგარიში"
        },
        "ატვირთეთ PDF ან სკანი ღილაკით „ფოტოების ან PDF-ის ატვირთვა“. ან გადაიღეთ ანგარიში კომპიუტერის კამერით ღილაკით „ანგარიშის გადაღება“.",
        {
            "text": "ან დააჭირეთ „გადაიღეთ ტელეფონით (QR კოდი)“. ტელეფონის კამერით დაასკანირეთ კოდი და იქ გადაუღეთ ანგარიშს ფოტო. ის აქ, კომპიუტერში შეინახება.",
            "label": "ტელეფონიდან"
        },
        {
            "text": "ქაღალდის ანგარიშს რამდენიმე გვერდი აქვს? მონიშნეთ „ეს ერთი ანგარიშის გვერდებია“, დაამატეთ ყველა გვერდი, ათამდე, და დააჭირეთ „ანგარიშის წაკითხვა და შენახვა“.",
            "label": "რამდენიმე გვერდი"
        },
        {
            "text": "ანგარიშს სერვერი კითხულობს. გრძელ ამონაწერს დრო სჭირდება, ამიტომ ეს ფანჯარა შეგიძლიათ დახუროთ. როცა მზად იქნება, მისი გადასახადები გვერდზე გამოჩნდება.",
            "label": "იკითხება სერვერზე"
        },
        {
            "text": "სააგენტოს საკუთარი პლაგინი ყველა გადასახადს კითხულობს: თარიღს, დროს, ტეგს ან სახელმწიფო ნომერს, გადასახადის პუნქტს და თანხას. თითოეული გადასახადი ინახება იმ მანქანაზე, რომელსაც ეს ტეგი ან ნომერი აქვს.",
            "label": "ყველა გადასახადი იკითხება"
        },
        {
            "text": "თუ გადასახადი სააგენტოს ანგარიშიდან უკვე ჩატვირთულია, ის ორჯერ არ დაემატება. აქ ათი ახალი გადასახადი შეინახა, ორი კი უკვე ჩაწერილი იყო. გადახდები და ანგარიშის საკომისიოები არ შედის.",
            "label": "ორჯერ არაფერი"
        },
        {
            "text": "დააჭირეთ ღილაკს „დახურვა“. ახლა გვერდზე ამონაწერის თარიღები ჩანს, მისი გადასახადებით თქვენს მანქანებზე.",
            "label": "თქვენს მანქანებზე"
        },
        {
            "text": "ეს მუშაობს ამ სააგენტოების ამონაწერებთან: E-ZPass (ყველა შტატში), SunPass, I-PASS, FasTrak, The Toll Roads, HCTRA, NTTA, ExpressToll, Peach Pass, PikePass და სხვა.",
            "label": "ბევრი სააგენტო"
        }
    ]
}

LANGS['hy'] = {
    "title": "Թղթային քաղվածքներ. վերբեռնեք, և տուրքերը կկարդան",
    "sub": "Թղթային քաղվածք կամ տուրքի հաշիվ. վերբեռնեք PDF-ը կամ լուսանկարը, և յուրաքանչյուր տուրք կհայտնվի ճիշտ մեքենայի վրա",
    "lines": [
        {
            "text": "Ամեն ճանապարհավճարի գործակալություն ամսական քաղվածք է ուղարկում, իսկ որոշ հաշիվներ թղթով են գալիս։ Դրանք ձեռքով մուտքագրել պետք չէ։ Բացեք Տուրքերի գործարքներ և սեղմեք Թղթային ճանապարհավճարի հաշիվ։",
            "label": "Թղթային ճանապարհավճարի հաշիվ"
        },
        "Սեղմեք Վերբեռնել լուսանկարներ կամ PDF՝ PDF կամ սկան ավելացնելու համար։ Կամ սեղմեք Լուսանկարել հաշիվը՝ համակարգչի տեսախցիկով նկարելու համար։",
        {
            "text": "Կամ սեղմեք Լուսանկարել հեռախոսով (QR կոդ)։ Հեռախոսի տեսախցիկով սկանավորեք կոդը և այնտեղ լուսանկարեք հաշիվը։ Այն կպահվի այստեղ՝ համակարգչում։",
            "label": "Հեռախոսից"
        },
        {
            "text": "Թղթային հաշիվը մի քանի էջ ունի՞։ Նշեք Սրանք մեկ հաշվի էջեր են, ավելացրեք բոլոր էջերը՝ մինչև տասը, և սեղմեք Կարդալ և պահպանել հաշիվը։",
            "label": "Մի քանի էջ"
        },
        {
            "text": "Հաշիվը կարդում է սերվերը։ Երկար քաղվածքը մի փոքր ժամանակ է պահանջում, ուստի կարող եք սեղմել Փակել։ Երբ պատրաստ լինի, տուրքերը կհայտնվեն էջում։",
            "label": "Կարդում է սերվերը"
        },
        {
            "text": "Գործակալության սեփական պլագինը կարդում է յուրաքանչյուր տուրք՝ ամսաթիվը, ժամը, թեգը կամ համարանիշը, տուրքի կետը և գումարը։ Ամեն տուրք պահվում է այն մեքենայի վրա, որն ունի այդ թեգը կամ համարանիշը։",
            "label": "Յուրաքանչյուր տուրք"
        },
        {
            "text": "Գործակալության հաշվից արդեն բեռնված տուրքը երկու անգամ չի ավելանում։ Այստեղ տասը նոր տուրք պահպանվեց, իսկ երկուսն արդեն գրանցված էին։ Վճարումներն ու հաշվի վճարները չեն ավելացվում։",
            "label": "Ոչինչ երկու անգամ"
        },
        {
            "text": "Սեղմեք Փակել։ Էջում հիմա երևում են քաղվածքի ամսաթվերը, իսկ տուրքերը՝ ձեր մեքենաների վրա։",
            "label": "Ձեր մեքենաների վրա"
        },
        {
            "text": "Այն աշխատում է հետևյալ քաղվածքների հետ՝ E-ZPass (բոլոր նահանգներում), SunPass, I-PASS, FasTrak, The Toll Roads, HCTRA, NTTA, ExpressToll, Peach Pass, PikePass և ուրիշներ։",
            "label": "Շատ գործակալություններ"
        }
    ]
}

LANGS['fa'] = {
    "title": "صورت‌حساب‌های کاغذی عوارض: بارگذاری کنید، عوارض خوانده می‌شود",
    "sub": "صورت‌حساب یا قبض کاغذی عوارض دارید؟ فایل PDF یا یک عکس بارگذاری کنید، تا هر عوارض روی ماشین درست ثبت شود",
    "lines": [
        {
            "text": "هر سازمان عوارض، هر ماه یک صورت‌حساب می‌فرستد. بعضی قبض‌ها هم کاغذی می‌آیند. لازم نیست آن‌ها را تایپ کنید. «تراکنش‌های عوارض» را باز کنید و «صورت‌حساب کاغذی عوارض» را بزنید.",
            "label": "صورت‌حساب کاغذی عوارض"
        },
        "با «بارگذاری عکس یا PDF»، فایل PDF یا اسکن را بگذارید. یا با «از صورت‌حساب عکس بگیرید»، با دوربین کامپیوتر از قبض عکس بگیرید.",
        {
            "text": "یا «عکس را با گوشی بگیرید (کد QR)» را بزنید. کد را با دوربین گوشی اسکن کنید و آن‌جا از قبض عکس بگیرید. عکس همین‌جا، روی کامپیوتر ذخیره می‌شود.",
            "label": "از گوشی شما"
        },
        {
            "text": "قبض کاغذی چند صفحه دارد؟ «این‌ها صفحات یک صورت‌حساب هستند» را تیک بزنید. همه صفحه‌ها را اضافه کنید، تا ده صفحه. بعد «خواندن و ذخیره صورت‌حساب» را بزنید.",
            "label": "چند صفحه"
        },
        {
            "text": "صورت‌حساب روی سرور خوانده می‌شود. صورت‌حساب بلند کمی طول می‌کشد. پس می‌توانید این پنجره را ببندید. وقتی کار تمام شد، عوارض آن در صفحه می‌آید.",
            "label": "خواندن روی سرور"
        },
        {
            "text": "افزونهٔ خود سازمان، همهٔ عوارض را می‌خواند: تاریخ، ساعت، برچسب یا پلاک، محل عوارض و مبلغ. هر عوارض روی ماشینی ثبت می‌شود که آن برچسب یا پلاک را دارد.",
            "label": "همه عوارض خوانده می‌شود"
        },
        {
            "text": "عوارضی که قبلاً از حساب سازمان آمده، دوباره اضافه نمی‌شود. این‌جا ده عوارض جدید ذخیره شد و دو عوارض از قبل ثبت شده بود. پرداخت‌ها و کارمزدهای حساب کنار گذاشته می‌شوند.",
            "label": "بدون تکرار"
        },
        {
            "text": "«بستن» را بزنید. حالا صفحه، تاریخ‌های صورت‌حساب را نشان می‌دهد و عوارض آن روی ماشین‌های شماست.",
            "label": "روی ماشین‌های شما"
        },
        {
            "text": "این روش با صورت‌حساب E-ZPass در همهٔ ایالت‌ها کار می‌کند. همین‌طور SunPass، I-PASS، FasTrak، The Toll Roads، HCTRA، NTTA، ExpressToll، Peach Pass، PikePass و بیشتر.",
            "label": "سازمان‌های بسیار"
        }
    ]
}

LANGS['ur'] = {
    "title": "کاغذی ٹول اسٹیٹمنٹس: اپ لوڈ کریں، ٹول خود پڑھے جاتے ہیں",
    "sub": "کاغذ پر اسٹیٹمنٹ یا ٹول بل: PDF یا تصویر اپ لوڈ کریں، اور ہر ٹول صحیح گاڑی میں پہنچ جاتا ہے",
    "lines": [
        {
            "text": "ہر ٹول ایجنسی ہر مہینے ایک اسٹیٹمنٹ بھیجتی ہے، اور کچھ بل کاغذ پر آتے ہیں۔ آپ کو انہیں خود ٹائپ نہیں کرنا پڑتا۔ ٹول ٹرانزیکشنز کھولیں اور کاغذی ٹول بل دبائیں۔",
            "label": "کاغذی ٹول بل"
        },
        "تصاویر یا PDF اپ لوڈ کریں، یا کمپیوٹر کے کیمرے سے بل کی تصویر لیں۔",
        {
            "text": "یا فون سے تصویر لیں (QR کوڈ) دبائیں۔ اپنے فون کے کیمرے سے کوڈ اسکین کریں اور وہیں بل کی تصویر کھینچیں۔ وہ یہیں، کمپیوٹر پر محفوظ ہو جاتی ہے۔",
            "label": "اپنے فون سے"
        },
        {
            "text": "کاغذی بل کے کئی صفحات ہیں؟ یہ ایک ہی بل کے صفحات ہیں پر نشان لگائیں۔ ہر صفحہ شامل کریں، زیادہ سے زیادہ دس۔ پھر بل پڑھیں اور محفوظ کریں دبائیں۔",
            "label": "کئی صفحات"
        },
        {
            "text": "بل سرور پر پڑھا جاتا ہے۔ لمبی اسٹیٹمنٹ میں کچھ وقت لگتا ہے، اس لیے آپ یہ ونڈو بند کر سکتے ہیں۔ کام پورا ہونے پر اس کے ٹول صفحے پر نظر آ جائیں گے۔",
            "label": "سرور پر پڑھائی"
        },
        {
            "text": "ایجنسی کا اپنا پلگ اِن ہر ٹول پڑھتا ہے: تاریخ، وقت، ٹیگ یا پلیٹ، ٹول پوائنٹ اور رقم۔ ہر ٹول اسی گاڑی میں محفوظ ہوتا ہے جس کا وہ ٹیگ یا پلیٹ ہے۔",
            "label": "ہر ٹول پڑھا جاتا ہے"
        },
        {
            "text": "جو ٹول پہلے ہی ایجنسی اکاؤنٹ سے آ چکا ہو، وہ دو بار شامل نہیں ہوتا۔ یہاں دس نئے ٹول محفوظ ہوئے، اور دو پہلے سے درج تھے۔ ادائیگیاں اور اکاؤنٹ فیس شامل نہیں کی جاتیں۔",
            "label": "کچھ دوبارہ نہیں"
        },
        {
            "text": "بند کریں دبائیں۔ اب صفحے پر اسٹیٹمنٹ کی تاریخیں نظر آتی ہیں، اور اس کے ٹول آپ کی گاڑیوں میں لگے ہوتے ہیں۔",
            "label": "آپ کی گاڑیوں پر"
        },
        {
            "text": "یہ ہر ریاست کے E-ZPass، SunPass، I-PASS، FasTrak، The Toll Roads، HCTRA، NTTA، ExpressToll، Peach Pass، PikePass اور مزید کی اسٹیٹمنٹس کے ساتھ کام کرتا ہے۔",
            "label": "کئی ایجنسیاں"
        }
    ]
}
