# UI, titles, names, taglines, dates — 16 languages

LANGS = ["en", "ar", "az", "tr", "ru", "fr", "de", "es", "pt", "id", "ur", "fa", "hi", "zh", "ja", "ko"]

LANG_META = {
    "en": {"dir": "ltr", "name": "English", "locale": "en"},
    "ar": {"dir": "rtl", "name": "العربية", "locale": "ar"},
    "az": {"dir": "ltr", "name": "Azərbaycan", "locale": "az"},
    "tr": {"dir": "ltr", "name": "Türkçe", "locale": "tr"},
    "ru": {"dir": "ltr", "name": "Русский", "locale": "ru"},
    "fr": {"dir": "ltr", "name": "Français", "locale": "fr"},
    "de": {"dir": "ltr", "name": "Deutsch", "locale": "de"},
    "es": {"dir": "ltr", "name": "Español", "locale": "es"},
    "pt": {"dir": "ltr", "name": "Português", "locale": "pt"},
    "id": {"dir": "ltr", "name": "Indonesia", "locale": "id"},
    "ur": {"dir": "rtl", "name": "اردو", "locale": "ur"},
    "fa": {"dir": "rtl", "name": "فارسی", "locale": "fa"},
    "hi": {"dir": "ltr", "name": "हिन्दी", "locale": "hi"},
    "zh": {"dir": "ltr", "name": "中文", "locale": "zh"},
    "ja": {"dir": "ltr", "name": "日本語", "locale": "ja"},
    "ko": {"dir": "ltr", "name": "한국어", "locale": "ko"},
}

def L(**kw):
    return kw

UI = {
    "brand_sub": L(en="Privacy", az="Məxfilik", ar="الخصوصية", tr="Gizlilik", ru="Конфиденциальность", fr="Confidentialité", de="Datenschutz", es="Privacidad", pt="Privacidade", id="Privasi", ur="رازداری", fa="حریم خصوصی", hi="गोपनीयता", zh="隐私", ja="プライバシー", ko="개인정보"),
    "title_home": L(en="Privacy policies", az="Məxfilik siyasətləri", ar="سياسات الخصوصية", tr="Gizlilik politikaları", ru="Политики конфиденциальности", fr="Politiques de confidentialité", de="Datenschutzrichtlinien", es="Políticas de privacidad", pt="Políticas de privacidade", id="Kebijakan privasi", ur="رازداری کی پالیسیاں", fa="سیاست‌های حریم خصوصی", hi="गोपनीयता नीतियाँ", zh="隐私政策", ja="プライバシーポリシー", ko="개인정보 처리방침"),
    "kicker": L(en="NibrasCode · Mahir Aliyev", az="NibrasCode · Mahir Aliyev", ar="نبراس كود · ماهر علييف", tr="NibrasCode · Mahir Aliyev", ru="NibrasCode · Махир Алиев", fr="NibrasCode · Mahir Aliyev", de="NibrasCode · Mahir Aliyev", es="NibrasCode · Mahir Aliyev", pt="NibrasCode · Mahir Aliyev", id="NibrasCode · Mahir Aliyev", ur="NibrasCode · ماہر علییف", fa="NibrasCode · ماهر علی‌یف", hi="NibrasCode · माहिर अलीयेव", zh="NibrasCode · Mahir Aliyev", ja="NibrasCode · Mahir Aliyev", ko="NibrasCode · Mahir Aliyev"),
    "apps_heading": L(en="Apps", az="Tətbiqlər", ar="التطبيقات", tr="Uygulamalar", ru="Приложения", fr="Applications", de="Apps", es="Aplicaciones", pt="Aplicativos", id="Aplikasi", ur="ایپس", fa="برنامه‌ها", hi="ऐप्स", zh="应用", ja="アプリ", ko="앱"),
    "read_policy": L(en="Read the policy", az="Siyasətə bax", ar="اقرأ السياسة", tr="Politikayı oku", ru="Читать политику", fr="Lire la politique", de="Richtlinie lesen", es="Leer la política", pt="Ler a política", id="Baca kebijakan", ur="پالیسی پڑھیں", fa="خواندن سیاست", hi="नीति पढ़ें", zh="阅读政策", ja="ポリシーを読む", ko="방침 읽기"),
    "back": L(en="All apps", az="Bütün tətbiqlər", ar="كل التطبيقات", tr="Tüm uygulamalar", ru="Все приложения", fr="Toutes les applications", de="Alle Apps", es="Todas las apps", pt="Todos os apps", id="Semua aplikasi", ur="تمام ایپس", fa="همهٔ برنامه‌ها", hi="सभी ऐप्स", zh="全部应用", ja="すべてのアプリ", ko="모든 앱"),
    "package": L(en="Package", az="Paket adı", ar="اسم الحزمة", tr="Paket adı", ru="Пакет", fr="Package", de="Paketname", es="Paquete", pt="Pacote", id="Nama paket", ur="پیکیج", fa="نام بسته", hi="पैकेज", zh="应用包名", ja="パッケージ名", ko="패키지 이름"),
    "updated": L(en="Last updated", az="Son yenilənmə", ar="آخر تحديث", tr="Son güncelleme", ru="Обновлено", fr="Dernière mise à jour", de="Zuletzt aktualisiert", es="Última actualización", pt="Última atualização", id="Terakhir diperbarui", ur="آخری تازہ کاری", fa="آخرین به‌روزرسانی", hi="अंतिम अद्यतन", zh="最近更新", ja="最終更新", ko="최종 업데이트"),
    "play": L(en="Google Play", az="Google Play", ar="جوجل بلاي", tr="Google Play", ru="Google Play", fr="Google Play", de="Google Play", es="Google Play", pt="Google Play", id="Google Play", ur="گوگل پلے", fa="گوگل پلی", hi="Google Play", zh="Google Play", ja="Google Play", ko="Google Play"),
    "web": L(en="Website", az="Sayt", ar="الموقع", tr="Web sitesi", ru="Сайт", fr="Site web", de="Website", es="Sitio web", pt="Site", id="Situs", ur="ویب سائٹ", fa="وب‌سایت", hi="वेबसाइट", zh="网站", ja="ウェブサイト", ko="웹사이트"),
    "github": L(en="Source on GitHub", az="GitHub-da mənbə", ar="المصدر على GitHub", tr="GitHub’da kaynak", ru="Исходный код на GitHub", fr="Code source sur GitHub", de="Quellcode auf GitHub", es="Código en GitHub", pt="Código no GitHub", id="Kode sumber di GitHub", ur="GitHub پر ماخذ", fa="کد منبع در GitHub", hi="GitHub पर स्रोत", zh="GitHub 上的源码", ja="GitHubのソース", ko="GitHub의 소스"),
    "theme_light": L(en="Light mode", az="İşıqlı rejim", ar="الوضع الفاتح", tr="Açık tema", ru="Светлая тема", fr="Thème clair", de="Helles Design", es="Tema claro", pt="Tema claro", id="Mode terang", ur="روشنی والا موڈ", fa="حالت روشن", hi="हल्का मोड", zh="浅色模式", ja="ライトモード", ko="라이트 모드"),
    "theme_dark": L(en="Dark mode", az="Qaranlıq rejim", ar="الوضع الداكن", tr="Koyu tema", ru="Тёмная тема", fr="Thème sombre", de="Dunkles Design", es="Tema oscuro", pt="Tema escuro", id="Mode gelap", ur="تاریک موڈ", fa="حالت تاریک", hi="गहरा मोड", zh="深色模式", ja="ダークモード", ko="다크 모드"),
    "language": L(en="Language", az="Dil", ar="اللغة", tr="Dil", ru="Язык", fr="Langue", de="Sprache", es="Idioma", pt="Idioma", id="Bahasa", ur="زبان", fa="زبان", hi="भाषा", zh="语言", ja="言語", ko="언어"),
    "footer_dev": L(en="Developer", az="Tərtibatçı", ar="المطوّر", tr="Geliştirici", ru="Разработчик", fr="Développeur", de="Entwickler", es="Desarrollador", pt="Desenvolvedor", id="Pengembang", ur="ڈویلپر", fa="توسعه‌دهنده", hi="डेवलपर", zh="开发者", ja="開発者", ko="개발자"),
    "footer_contact": L(en="Contact", az="Əlaqə", ar="التواصل", tr="İletişim", ru="Контакт", fr="Contact", de="Kontakt", es="Contacto", pt="Contato", id="Kontak", ur="رابطہ", fa="تماس", hi="संपर्क", zh="联系", ja="連絡先", ko="문의"),
    "not_found": L(en="Page not found", az="Səhifə tapılmadı", ar="الصفحة غير موجودة", tr="Sayfa bulunamadı", ru="Страница не найдена", fr="Page introuvable", de="Seite nicht gefunden", es="Página no encontrada", pt="Página não encontrada", id="Halaman tidak ditemukan", ur="صفحہ نہیں ملا", fa="صفحه پیدا نشد", hi="पृष्ठ नहीं मिला", zh="找不到页面", ja="ページが見つかりません", ko="페이지를 찾을 수 없습니다"),
}

UI["lede"] = L(
    en="A quiet home for the privacy policy of every NibrasCode app. Written to be accurate. This site has no analytics, ads or trackers.",
    az="NibrasCode tətbiqlərinin məxfilik siyasətləri — bir yerdə, izləməsiz. Mətnlər tətbiqlərin real davranışına uyğun yazılıb.",
    ar="موطن هادئ لسياسة الخصوصية الخاصة بكل تطبيق من تطبيقات نبراس كود. كُتبت بدقة، وهذا الموقع بلا تحليلات أو إعلانات أو أدوات تتبّع.",
    tr="Her NibrasCode uygulamasının gizlilik politikası için sakin bir yer. Metinler doğru olsun diye yazıldı. Bu sitede analitik, reklam veya izleyici yoktur.",
    ru="Спокойное место для политики конфиденциальности каждого приложения NibrasCode. Тексты написаны так, чтобы быть точными. На этом сайте нет аналитики, рекламы и трекеров.",
    fr="Un lieu calme pour la politique de confidentialite de chaque application NibrasCode. Redigee pour etre exacte. Ce site n a ni analytics, ni publicite, ni traqueurs.",
    de="Ein ruhiger Ort fuer die Datenschutzrichtlinie jeder NibrasCode-App. Sorgfaeltig und sachlich verfasst. Diese Website hat keine Analyse-, Werbe- oder Tracking-Tools.",
    es="Un lugar sereno para la politica de privacidad de cada app de NibrasCode. Redactada para ser precisa. Este sitio no tiene analitica, anuncios ni rastreadores.",
    pt="Um espaco calmo para a politica de privacidade de cada app da NibrasCode. Redigida para ser precisa. Este site nao tem analitica, anuncios nem rastreadores.",
    id="Tempat yang tenang untuk kebijakan privasi setiap aplikasi NibrasCode. Ditulis agar akurat. Situs ini tanpa analitik, iklan, atau pelacak.",
    ur="ہر NibrasCode ایپ کی رازداری کی پالیسی کے لیے ایک خاموش جگہ۔ درستگی کے ساتھ لکھی گئی۔ اس سائٹ پر تجزیات، اشتہارات یا ٹریکر نہیں ہیں۔",
    fa="خانه‌ای آرام برای سیاست حریم خصوصی هر برنامهٔ NibrasCode. با دقت نوشته شده است. این سایت هیچ تحلیل، تبلیغ یا ردیابی ندارد.",
    hi="हर NibrasCode ऐप की गोपनीयता नीति के लिए एक शांत जगह। सटीक रखने के लिए लिखी गई। इस साइट पर विश्लेषण, विज्ञापन या ट्रैकर नहीं हैं।",
    zh="这里汇集了每款 NibrasCode 应用的隐私政策，力求准确。本站没有分析、广告或跟踪器。",
    ja="NibrasCodeのすべてのアプリのプライバシーポリシーを、正確さを大切にしてまとめた静かな場所です。このサイトに分析、広告、トラッカーはありません。",
    ko="모든 NibrasCode 앱의 개인정보 처리방침을 정확하게 모은 조용한 공간입니다. 이 사이트에는 분석, 광고, 추적기가 없습니다.",
)

UI["footer_fine"] = L(
    en="This website stores only your language and theme choice on your device. It does not set tracking cookies and does not load third-party scripts.",
    az="Bu sayt yalnız dil və tema seçiminizi cihazınızda saxlayır. İzləmə çərəzləri yoxdur, üçüncü tərəf skriptləri yüklənmir.",
    ar="يحفظ هذا الموقع على جهازك اختيار اللغة والمظهر فقط. لا يضع ملفات تعريف ارتباط للتتبّع ولا يحمّل سكربتات من أطراف ثالثة.",
    tr="Bu site yalnızca dil ve tema seçiminizi cihazınızda saklar. İzleme çerezleri koymaz ve üçüncü taraf betikleri yüklemez.",
    ru="Этот сайт сохраняет на вашем устройстве только выбранный язык и тему. Он не ставит трекинговые cookie и не загружает сторонние скрипты.",
    fr="Ce site n enregistre sur votre appareil que le choix de la langue et du theme. Il ne depose pas de cookies de suivi et ne charge pas de scripts tiers.",
    de="Diese Website speichert auf Ihrem Geraet nur die gewaehlte Sprache und das Design. Sie setzt keine Tracking-Cookies und laedt keine Skripte Dritter.",
    es="Este sitio guarda en su dispositivo solo el idioma y el tema elegidos. No instala cookies de seguimiento ni carga scripts de terceros.",
    pt="Este site guarda no seu dispositivo apenas o idioma e o tema escolhidos. Nao define cookies de rastreamento nem carrega scripts de terceiros.",
    id="Situs ini hanya menyimpan pilihan bahasa dan tema di perangkat Anda. Tidak memasang cookie pelacak dan tidak memuat skrip pihak ketiga.",
    ur="یہ سائٹ آپ کے آلے پر صرف زبان اور تھیم کا انتخاب محفوظ کرتی ہے۔ ٹریکنگ کوکیز نہیں لگاتی اور فریقِ ثالث اسکرپٹ نہیں چلاتی۔",
    fa="این سایت فقط انتخاب زبان و طرح را روی دستگاه شما ذخیره می‌کند. کوکی ردیابی نمی‌گذارد و اسکریپت شخص ثالث بارگذاری نمی‌کند.",
    hi="यह साइट आपके डिवाइस पर केवल भाषा और थीम का चयन सहेजती है। यह ट्रैकिंग कुकी नहीं लगाती और तृतीय-पक्ष स्क्रिप्ट नहीं लोड करती।",
    zh="本站仅在您的设备上保存语言和主题选择。不设置跟踪 Cookie，也不加载第三方脚本。",
    ja="このサイトは、言語とテーマの選択だけを端末に保存します。トラッキングCookieは設定せず、第三者のスクリプトも読み込みません。",
    ko="이 사이트는 언어와 테마 선택만 기기에 저장합니다. 추적 쿠키를 심지 않으며 제3자 스크립트를 불러오지 않습니다.",
)

UI["not_found_le"] = L(
    en="That address is not on this site. You can return to the list of privacy policies.",
    az="Bu ünvan saytda yoxdur. Məxfilik siyasətlərinin siyahısına qayıda bilərsiniz.",
    ar="هذا العنوان غير موجود في الموقع. يمكنك العودة إلى قائمة سياسات الخصوصية.",
    tr="Bu adres sitede yok. Gizlilik politikaları listesine dönebilirsiniz.",
    ru="Этого адреса на сайте нет. Можно вернуться к списку политик конфиденциальности.",
    fr="Cette adresse n existe pas sur ce site. Vous pouvez revenir a la liste des politiques de confidentialite.",
    de="Diese Adresse gibt es auf dieser Website nicht. Sie koennen zur Liste der Datenschutzrichtlinien zurueckkehren.",
    es="Esa direccion no esta en este sitio. Puede volver a la lista de politicas de privacidad.",
    pt="Esse endereco nao esta neste site. Pode voltar a lista de politicas de privacidade.",
    id="Alamat itu tidak ada di situs ini. Anda dapat kembali ke daftar kebijakan privasi.",
    ur="یہ پتہ اس سائٹ پر نہیں ہے۔ آپ رازداری کی پالیسیوں کی فہرست پر واپس جا سکتے ہیں۔",
    fa="این نشانی در این سایت نیست. می‌توانید به فهرست سیاست‌های حریم خصوصی بازگردید.",
    hi="यह पता इस साइट पर नहीं है। आप गोपनीयता नीतियों की सूची पर वापस जा सकते हैं।",
    zh="此地址不在本站。您可以返回隐私政策列表。",
    ja="このアドレスはこのサイトにありません。プライバシーポリシーの一覧に戻れます。",
    ko="이 주소는 이 사이트에 없습니다. 개인정보 처리방침 목록으로 돌아갈 수 있습니다.",
)
