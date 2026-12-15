# -*- coding: utf-8 -*-
"""YouTube metadata for the languages beyond English and Spanish.

youtube.py builds the titles and descriptions from these, publish.py takes the caption /
default-language code and the tags. A language here gets its own series playlist, created
by publish.py the first time a video of that language is published (mp4/playlists.json,
group "series"). The topic playlists stay English and Spanish only.

The playlist description names only the episodes that exist in the language; widen it when
a new batch of episodes is translated (langs/<lang>_<range>.py).
"""

META = {
    'tr': {
        'yt': 'tr',
        'language': 'Turkish',
        'series': 'MyEZToll Filo Sahibi Portalı',
        'partner': 'MyEZToll İş Ortağı Rehberi',
        'blurb': ('MyEZToll filo sahibi portalı, ekran ekran. Bu seri portalın her sayfasını '
                  'anlatır: ne işe yaradığını, her alanın ne yaptığını ve filo sahiplerine '
                  'para kaybettiren hataları.'),
        'footer': ('Her ekranın her alanını anlatan yazılı rehber: myeztoll.com\n'
                   'Portal: owner.myeztoll.com\n\n'
                   'Bu videoda altyazı var: CC düğmesiyle açın.'),
        'tags': ['myeztoll', 'filo yönetimi', 'araç kiralama yazılımı', 'geçiş ücreti yönetimi',
                 'kiralık filo', 'köprü otoyol geçiş ücreti', 'araç paylaşımı', 'turo', 'filo sahibi',
                 'eğitim'],
        'playlist_title': 'MyEZToll Filo Sahibi Portalı — Eğitim serisi',
        'playlist_description': (
            'MyEZToll filo sahibi portalı, sırayla, ilk girişinizden itibaren.\n\n'
            '1–8. bölümler ilk haftanız: portal turu, ayarlarınız, geçiş ücreti kurumlarını '
            'bağlamak, araç listesi, filoyu sisteme almak, transponderlar, fiyatlar ve '
            'rezervasyonlar. Yeni bölümler eklenecek.\n\n'
            'Tüm videolarda altyazı var. Yazılı rehber: myeztoll.com\n'
            'Portal: owner.myeztoll.com'),
    },
    'uk': {
        'yt': 'uk',
        'language': 'Ukrainian',
        'series': 'Портал власника MyEZToll',
        'partner': 'Посібник партнера MyEZToll',
        'blurb': ('Портал власника MyEZToll, екран за екраном. Ця серія проходить кожну сторінку '
                  'порталу: для чого вона, що робить кожне поле, і помилки, які коштують власникам '
                  'автопарків грошей.'),
        'footer': ('Письмовий посібник описує кожне поле на кожному екрані: myeztoll.com\n'
                   'Портал: owner.myeztoll.com\n\n'
                   'У цьому відео є субтитри — увімкніть їх кнопкою CC.'),
        'tags': ['myeztoll', 'управління автопарком', 'програма для прокату авто',
                 'платні дороги', 'автопарк для оренди', 'каршеринг', 'turo', 'власник автопарку',
                 'інструкція'],
        'playlist_title': 'Портал власника MyEZToll — серія уроків',
        'playlist_description': (
            'Портал власника MyEZToll по порядку, від першого входу.\n\n'
            'Епізоди 1–8 — ваш перший тиждень: огляд порталу, налаштування, підключення органів '
            'платних доріг, список автомобілів, додавання автопарку, транспондери, ціни та '
            'бронювання. Нові епізоди з’являться згодом.\n\n'
            'Субтитри в кожному відео. Письмовий посібник: myeztoll.com\n'
            'Портал: owner.myeztoll.com'),
    },
    'uz': {
        'yt': 'uz',
        'language': 'Uzbek',
        'series': 'MyEZToll avtopark egasi portali',
        'partner': "MyEZToll hamkorlar qo'llanmasi",
        'blurb': ("MyEZToll avtopark egasi portali, ekranma-ekran. Bu seriya portalning har bir "
                  "sahifasini ko'rsatadi: u nima uchun kerak, har bir maydon nima qiladi va "
                  "avtopark egalariga pul yo'qotadigan xatolar."),
        'footer': ("Har bir ekrandagi har bir maydon haqida yozma qo'llanma: myeztoll.com\n"
                   'Portal: owner.myeztoll.com\n\n'
                   "Bu videoda subtitrlar bor — ularni CC tugmasi bilan yoqing."),
        'tags': ['myeztoll', 'avtopark boshqaruvi', 'avtomobil ijarasi dasturi',
                 "yo'l to'lovlari", 'ijara avtoparki', 'karshering', 'turo', 'avtopark egasi',
                 "qo'llanma"],
        'playlist_title': "MyEZToll avtopark egasi portali — darslar seriyasi",
        'playlist_description': (
            "MyEZToll avtopark egasi portali, tartib bilan, birinchi kirishingizdan boshlab.\n\n"
            "1–8-qismlar — birinchi haftangiz: portal bo'ylab sayohat, sozlamalar, yo'l to'lovi "
            "agentliklarini ulash, avtomobillar ro'yxati, avtoparkni kiritish, transponderlar, "
            "narxlar va bronlar. Yangi qismlar qo'shiladi.\n\n"
            "Har bir videoda subtitrlar bor. Yozma qo'llanma: myeztoll.com\n"
            'Portal: owner.myeztoll.com'),
    },
    'ka': {
        'yt': 'ka',
        'language': 'Georgian',
        'series': 'MyEZToll-ის მფლობელის პორტალი',
        'partner': 'MyEZToll-ის პარტნიორის სახელმძღვანელო',
        'blurb': ('MyEZToll-ის მფლობელის პორტალი, ეკრან-ეკრან. ეს სერია გადის პორტალის ყველა '
                  'გვერდს: რისთვის არის, რას აკეთებს თითოეული ველი და რა შეცდომები უჯდება '
                  'ავტოპარკის მფლობელებს ფული.'),
        'footer': ('წერილობითი სახელმძღვანელო ყველა ეკრანის ყველა ველზე: myeztoll.com\n'
                   'პორტალი: owner.myeztoll.com\n\n'
                   'ამ ვიდეოს აქვს სუბტიტრები — ჩართეთ CC ღილაკით.'),
        'tags': ['myeztoll', 'ავტოპარკის მართვა', 'მანქანების გაქირავების პროგრამა',
                 'ფასიანი გზები', 'საიჯარო ავტოპარკი', 'კარშერინგი', 'turo',
                 'ავტოპარკის მფლობელი', 'ინსტრუქცია'],
        'playlist_title': 'MyEZToll-ის მფლობელის პორტალი — გაკვეთილების სერია',
        'playlist_description': (
            'MyEZToll-ის მფლობელის პორტალი თანმიმდევრობით, პირველი შესვლიდან.\n\n'
            'ეპიზოდები 1–8 თქვენი პირველი კვირაა: პორტალის მიმოხილვა, პარამეტრები, საგზაო '
            'სააგენტოების დაკავშირება, მანქანების სია, ავტოპარკის შეყვანა, ტრანსპონდერები, '
            'ფასები და ჯავშნები. ახალი ეპიზოდები დაემატება.\n\n'
            'სუბტიტრები ყველა ვიდეოში. წერილობითი სახელმძღვანელო: myeztoll.com\n'
            'პორტალი: owner.myeztoll.com'),
    },
    'hy': {
        'yt': 'hy',
        'language': 'Armenian',
        'series': 'MyEZToll սեփականատիրոջ պորտալ',
        'partner': 'MyEZToll գործընկերոջ ուղեցույց',
        'blurb': ('MyEZToll սեփականատիրոջ պորտալը՝ էկրան առ էկրան։ Այս շարքն անցնում է պորտալի '
                  'յուրաքանչյուր էջով՝ ինչի համար է այն, ինչ է անում յուրաքանչյուր դաշտը, և '
                  'այն սխալները, որոնք ավտոպարկի սեփականատերերին գումար են արժենում։'),
        'footer': ('Գրավոր ուղեցույցը նկարագրում է յուրաքանչյուր էկրանի յուրաքանչյուր դաշտը՝ '
                   'myeztoll.com\n'
                   'Պորտալ՝ owner.myeztoll.com\n\n'
                   'Այս տեսանյութն ունի ենթագրեր․ միացրեք դրանք CC կոճակով։'),
        'tags': ['myeztoll', 'ավտոպարկի կառավարում', 'մեքենաների վարձույթի ծրագիր',
                 'ճանապարհավճար', 'վարձակալական ավտոպարկ', 'քարշերինգ', 'turo',
                 'ավտոպարկի սեփականատեր', 'ուղեցույց'],
        'playlist_title': 'MyEZToll սեփականատիրոջ պորտալ — դասերի շարք',
        'playlist_description': (
            'MyEZToll սեփականատիրոջ պորտալը՝ հերթականությամբ, առաջին մուտքից սկսած։\n\n'
            'Դրվագներ 1–8-ը ձեր առաջին շաբաթն են՝ պորտալի շրջայց, կարգավորումներ, '
            'ճանապարհավճարի գործակալությունների միացում, մեքենաների ցանկ, ավտոպարկի ավելացում, '
            'տրանսպոնդերներ, գներ և ամրագրումներ։ Նոր դրվագներ կավելացվեն։\n\n'
            'Ենթագրեր՝ բոլոր տեսանյութերում։ Գրավոր ուղեցույց՝ myeztoll.com\n'
            'Պորտալ՝ owner.myeztoll.com'),
    },
    'fa': {
        'yt': 'fa',
        'language': 'Persian',
        'series': 'پورتال مالک MyEZToll',
        'partner': 'راهنمای همکاران MyEZToll',
        'blurb': ('پورتال مالک MyEZToll، صفحه به صفحه. این مجموعه همهٔ صفحه‌های پورتال را مرور '
                  'می‌کند: هر صفحه برای چیست، هر فیلد چه می‌کند، و اشتباه‌هایی که برای صاحبان '
                  'ناوگان هزینه دارد.'),
        'footer': ('راهنمای نوشتاری همهٔ فیلدهای همهٔ صفحه‌ها: myeztoll.com\n'
                   'پورتال: owner.myeztoll.com\n\n'
                   'این ویدیو زیرنویس دارد؛ با دکمهٔ CC روشنش کنید.'),
        'tags': ['myeztoll', 'مدیریت ناوگان', 'نرم‌افزار اجاره خودرو', 'عوارض جاده',
                 'ناوگان اجاره‌ای', 'اشتراک خودرو', 'turo', 'صاحب ناوگان', 'آموزش'],
        'playlist_title': 'پورتال مالک MyEZToll — مجموعهٔ آموزشی',
        'playlist_description': (
            'پورتال مالک MyEZToll به ترتیب، از نخستین ورود شما.\n\n'
            'قسمت‌های ۱ تا ۸ هفتهٔ اول شماست: گشتی در پورتال، تنظیمات، اتصال سازمان‌های عوارضی، '
            'فهرست خودروها، آوردن ناوگان به سیستم، ترانسپوندرها، قیمت‌ها و رزروها. '
            'قسمت‌های تازه اضافه خواهند شد.\n\n'
            'همهٔ ویدیوها زیرنویس دارند. راهنمای نوشتاری: myeztoll.com\n'
            'پورتال: owner.myeztoll.com'),
    },
    'ur': {
        'yt': 'ur',
        'language': 'Urdu',
        'series': 'MyEZToll مالک پورٹل',
        'partner': 'MyEZToll پارٹنر گائیڈ',
        'blurb': ('MyEZToll مالک پورٹل، ایک ایک اسکرین کر کے۔ یہ سلسلہ پورٹل کے ہر صفحے سے گزرتا '
                  'ہے: وہ کس لیے ہے، ہر خانہ کیا کرتا ہے، اور وہ غلطیاں جن سے بیڑے کے مالکان کا '
                  'پیسہ ضائع ہوتا ہے۔'),
        'footer': ('ہر اسکرین کے ہر خانے کی تحریری گائیڈ: myeztoll.com\n'
                   'پورٹل: owner.myeztoll.com\n\n'
                   'اس ویڈیو میں سب ٹائٹل موجود ہیں — CC بٹن سے آن کریں۔'),
        'tags': ['myeztoll', 'بیڑے کا انتظام', 'کار کرایہ سافٹ ویئر', 'ٹول ٹیکس',
                 'کرایے کا بیڑا', 'کار شیئرنگ', 'turo', 'بیڑے کا مالک', 'ٹیوٹوریل'],
        'playlist_title': 'MyEZToll مالک پورٹل — ٹیوٹوریل سلسلہ',
        'playlist_description': (
            'MyEZToll مالک پورٹل، ترتیب سے، آپ کے پہلے لاگ ان سے۔\n\n'
            'اقساط 1 تا 8 آپ کا پہلا ہفتہ ہیں: پورٹل کی سیر، ترتیبات، ٹول ایجنسیاں جوڑنا، '
            'گاڑیوں کی فہرست، بیڑا سسٹم میں لانا، ٹرانسپونڈرز، قیمتیں اور بکنگ۔ '
            'نئی اقساط شامل کی جائیں گی۔\n\n'
            'ہر ویڈیو میں سب ٹائٹل۔ تحریری گائیڈ: myeztoll.com\n'
            'پورٹل: owner.myeztoll.com'),
    },
}
