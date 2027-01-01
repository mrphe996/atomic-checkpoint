"""Translations of the public pages (home, prices, log in, first sign-up screen) for visitors: Arabic, Hindi, Chinese.
Writes web/i18n/{ar,hi,zh}.json (English text -> translation). The app looks text up exactly (web/app.js, TR / trDom),
so a row here must match the English on the page character for character. Run: python3 tools/i18n_public.py"""
import json, os

ROWS = [
    # header and footer
    ("Home", "الرئيسية", "होम", "首页"),
    ("Dashboard", "لوحتي", "डैशबोर्ड", "学习主页"),
    ("Stages", "المراحل", "स्टेज", "年级"),
    ("Course", "المقرر", "कोर्स", "课程"),
    ("Question Bank", "بنك الأسئلة", "प्रश्न बैंक", "题库"),
    ("Tests & exams", "الاختبارات والامتحانات", "टेस्ट और परीक्षा", "测试与考试"),
    ("Primary", "الابتدائية", "प्राइमरी", "小学阶段"),
    ("Lower Secondary", "الإعدادية", "लोअर सेकेंडरी", "初中阶段"),
    ("Science", "العلوم", "विज्ञान", "科学"),
    ("Mathematics", "الرياضيات", "गणित", "数学"),
    ("English", "اللغة الإنجليزية", "अंग्रेज़ी", "英语"),
    ("English (ESL)", "الإنجليزية (لغة ثانية)", "अंग्रेज़ी (ESL)", "英语（第二语言）"),
    ("See all courses", "عرض كل المقررات", "सभी कोर्स देखें", "查看全部课程"),
    ("Prices", "الأسعار", "शुल्क", "价格"),
    ("Pricing", "الأسعار", "शुल्क", "价格"),
    ("Free test", "تجربة مجانية", "मुफ़्त परीक्षण", "免费试用"),
    ("Help", "المساعدة", "सहायता", "帮助"),
    ("Verify a certificate", "التحقق من شهادة", "प्रमाणपत्र जाँचें", "验证证书"),
    ("Log in", "تسجيل الدخول", "लॉग इन", "登录"),
    ("Sign up free", "سجّل مجانًا", "मुफ़्त साइन अप", "免费注册"),
    ("Learners", "المتعلمون", "विद्यार्थी", "学习者"),
    ("All courses", "كل المقررات", "सभी कोर्स", "全部课程"),
    ("News & roadmap", "الأخبار وخطة التطوير", "समाचार और योजना", "动态与规划"),
    ("Help & contact", "المساعدة والتواصل", "सहायता और संपर्क", "帮助与联系"),
    ("Legal", "الشروط القانونية", "कानूनी", "法律条款"),
    ("Terms & conditions", "الشروط والأحكام", "नियम और शर्तें", "服务条款"),
    ("Privacy policy", "سياسة الخصوصية", "गोपनीयता नीति", "隐私政策"),
    ("Privacy for learners", "الخصوصية للمتعلمين", "विद्यार्थियों के लिए गोपनीयता", "学习者隐私说明"),
    ("Cookie policy", "سياسة ملفات الارتباط", "कुकी नीति", "Cookie 政策"),
    ("My progress", "تقدّمي", "मेरी प्रगति", "我的进度"),
    ("Daily practice for Cambridge learners", "تدريب يومي لطلاب كامبريدج", "कैम्ब्रिज विद्यार्थियों के लिए रोज़ का अभ्यास", "剑桥课程学习者的每日练习"),
    ("Camday courses and lesson videos are produced by Atomic Education and aligned to Cambridge curriculum frameworks (Primary Science 0097, Lower Secondary Science 0893, Primary Mathematics 0096, Lower Secondary Mathematics 0862). Checkpoint-format papers are written by Camday – they are not Cambridge papers. Camday is not affiliated with or endorsed by Cambridge University Press & Assessment.",
     "مقررات Camday وفيديوهات دروسها من إنتاج Atomic Education وهي متوافقة مع أطر مناهج كامبريدج (العلوم الابتدائية 0097، العلوم الإعدادية 0893، الرياضيات الابتدائية 0096، الرياضيات الإعدادية 0862). أوراق الامتحان بصيغة Checkpoint من إعداد Camday وليست أوراق كامبريدج. Camday غير تابعة لمطبعة وتقييم جامعة كامبريدج ولا معتمدة منها.",
     "Camday के कोर्स और पाठ वीडियो Atomic Education द्वारा बनाए गए हैं और कैम्ब्रिज पाठ्यक्रम ढाँचों (प्राइमरी विज्ञान 0097, लोअर सेकेंडरी विज्ञान 0893, प्राइमरी गणित 0096, लोअर सेकेंडरी गणित 0862) के अनुरूप हैं। Checkpoint प्रारूप के प्रश्नपत्र Camday ने लिखे हैं – वे कैम्ब्रिज के प्रश्नपत्र नहीं हैं। Camday का Cambridge University Press & Assessment से कोई संबंध या अनुमोदन नहीं है।",
     "Camday 的课程和教学视频由 Atomic Education 制作，并对应剑桥课程框架（小学科学 0097、初中科学 0893、小学数学 0096、初中数学 0862）。Checkpoint 形式的试卷由 Camday 编写，并非剑桥官方试卷。Camday 与剑桥大学出版与考评局没有隶属关系，也未获其认可。"),
    ("Written by the Camday teaching team · Camday is made by Atomic Education", "من إعداد فريق التدريس في Camday · Camday من صنع Atomic Education", "Camday शिक्षण टीम द्वारा लिखित · Camday को Atomic Education ने बनाया है", "由 Camday 教学团队编写 · Camday 由 Atomic Education 出品"),
    # home: hero and course picker
    ("New from 1 January 2027: 6-month and 1-year plans – the 1-year plan adds Tutor Camday", "جديد من 1 يناير 2027: خطة 6 أشهر وخطة سنة – خطة السنة تضيف Tutor Camday", "1 जनवरी 2027 से नया: 6 महीने और 1 साल के प्लान – 1 साल के प्लान में Tutor Camday भी", "2027 年 1 月 1 日起：6 个月和 1 年两种方案，1 年方案含 Tutor Camday"),
    ("See what is new ›", "اطّلع على الجديد ›", "नया क्या है देखें ›", "查看更新 ›"),
    ("Science · Mathematics · English · Stages 1 to 9", "العلوم · الرياضيات · الإنجليزية · المراحل 1 إلى 9", "विज्ञान · गणित · अंग्रेज़ी · स्टेज 1 से 9", "科学 · 数学 · 英语 · 1 至 9 年级"),
    ("Try the whole course.", "جرّب المقرر كاملًا.", "पूरा कोर्स आज़माएँ।", "完整体验课程。"),
    ("Right here, right now.", "هنا والآن.", "यहीं, अभी।", "就在这里，现在开始。"),
    ("No sign-up. Choose any subject and stage, watch a real lesson and try its practice questions — all on this page.", "بدون تسجيل. اختر أي مادة ومرحلة، شاهد درسًا حقيقيًا وجرّب أسئلة التدريب — كل ذلك في هذه الصفحة.", "साइन अप की ज़रूरत नहीं। कोई भी विषय और स्टेज चुनें, एक असली पाठ देखें और उसके अभ्यास प्रश्न हल करें — सब इसी पेज पर।", "无需注册。任选学科和年级，观看一节真实的课并试做练习题——都在本页完成。"),
    ("Start the tour", "ابدأ الجولة", "टूर शुरू करें", "开始体验"),
    ("Open a free lesson", "افتح درسًا مجانيًا", "एक मुफ़्त पाठ खोलें", "打开一节免费课"),
    ("Explore the courses for Cambridge Stages 1 to 9", "استكشف مقررات كامبريدج للمراحل 1 إلى 9", "कैम्ब्रिज स्टेज 1 से 9 के कोर्स देखें", "浏览剑桥 1 至 9 年级课程"),
    ("Choose a course", "اختر مقررًا", "कोर्स चुनें", "选择课程"),
    ("Subject", "المادة", "विषय", "学科"),
    ("Stage", "المرحلة", "स्टेज", "年级"),
    ("View", "عرض", "देखें", "查看"),
    ("Lessons that ask questions", "دروس تطرح الأسئلة", "सवाल पूछने वाले पाठ", "会提问的课"),
    ("Practice for every topic", "تدريب لكل موضوع", "हर विषय-वस्तु का अभ्यास", "每个知识点都有练习"),
    ("Unit Tests and a certificate", "اختبارات الوحدات وشهادة", "यूनिट टेस्ट और प्रमाणपत्र", "单元测试与证书"),
    ("Learn it, practice it, prove it", "تعلّم، تدرّب، أثبت", "सीखो, अभ्यास करो, साबित करो", "学会它，练熟它，证明它"),
    # home: demo
    ("Free preview", "معاينة مجانية", "मुफ़्त झलक", "免费预览"),
    ("Watch", "شاهد", "देखें", "观看"),
    ("The lesson for this topic", "درس هذا الموضوع", "इस विषय-वस्तु का पाठ", "本知识点的课"),
    ("Practice", "تدرّب", "अभ्यास", "练习"),
    ("Questions with instant feedback", "أسئلة مع تصحيح فوري", "तुरंत फ़ीडबैक वाले प्रश्न", "即时反馈的题目"),
    ("Experiment", "تجربة", "प्रयोग", "实验"),
    ("A hands-on experiment in every unit", "تجربة عملية في كل وحدة", "हर यूनिट में एक प्रयोग", "每个单元一个动手实验"),
    ("Test", "اختبار", "टेस्ट", "测试"),
    ("Unit Tests – with an account", "اختبارات الوحدات – بحساب", "यूनिट टेस्ट – खाते के साथ", "单元测试——需要账号"),
    ("Progress", "التقدّم", "प्रगति", "进度"),
    ("Your progress – with an account", "تقدّمك – بحساب", "आपकी प्रगति – खाते के साथ", "学习进度——需要账号"),
    ("This is the first topic of the course.", "هذا أول موضوع في المقرر.", "यह कोर्स की पहली विषय-वस्तु है।", "这是课程的第一个知识点。"),
    ("Open this lesson", "افتح هذا الدرس", "यह पाठ खोलें", "打开这节课"),
    ("Every Science unit ends with an experiment on screen: predict, set up a fair test, measure and write a conclusion – with a worksheet to print. Passing it opens the Unit Test.", "تنتهي كل وحدة علوم بتجربة على الشاشة: توقّع، جهّز اختبارًا عادلًا، قِس واكتب استنتاجًا – مع ورقة عمل للطباعة. اجتيازها يفتح اختبار الوحدة.", "विज्ञान की हर यूनिट स्क्रीन पर एक प्रयोग से पूरी होती है: अनुमान लगाएँ, निष्पक्ष परीक्षण तैयार करें, मापें और निष्कर्ष लिखें – साथ में छापने के लिए वर्कशीट। इसे पास करने पर यूनिट टेस्ट खुलता है।", "每个科学单元都以一个屏幕上的实验结束：预测、设计公平测试、测量并写出结论，还配有可打印的实验单。通过实验后即可参加单元测试。"),
    ("This guide video is free to watch. The experiments open with a plan.", "فيديو الإرشاد هذا مجاني. تُفتح التجارب مع الاشتراك في خطة.", "यह गाइड वीडियो मुफ़्त है। प्रयोग प्लान लेने पर खुलते हैं।", "这段指导视频可免费观看。购买方案后即可动手做实验。"),
    ("Sign up to do the experiments", "سجّل لإجراء التجارب", "प्रयोग करने के लिए साइन अप करें", "注册后做实验"),
    ("Unit Tests open with an account", "اختبارات الوحدات تُفتح بحساب", "यूनिट टेस्ट खाते के साथ खुलते हैं", "注册账号后可参加单元测试"),
    ("Progress is saved in your account", "يُحفظ التقدّم في حسابك", "प्रगति आपके खाते में सुरक्षित रहती है", "学习进度保存在你的账号中"),
    ("Create an account and choose a plan to open every lesson, the Unit Tests, the exam papers and your progress page.", "أنشئ حسابًا واختر خطة لفتح كل الدروس واختبارات الوحدات وأوراق الامتحان وصفحة تقدّمك.", "हर पाठ, यूनिट टेस्ट, परीक्षा प्रश्नपत्र और अपना प्रगति पेज खोलने के लिए खाता बनाएँ और प्लान चुनें।", "创建账号并选择方案，即可打开全部课程、单元测试、考试试卷和进度页面。"),
    ("Sign up", "سجّل", "साइन अप", "注册"),
    # home: library and inside every course
    ("WHAT IS INSIDE", "ماذا في الداخل", "अंदर क्या है", "内容一览"),
    ("A whole library for Cambridge Stages 1 to 9", "مكتبة كاملة لمراحل كامبريدج 1 إلى 9", "कैम्ब्रिज स्टेज 1 से 9 के लिए पूरी लाइब्रेरी", "覆盖剑桥 1 至 9 年级的完整资源库"),
    ("video and picture lessons", "دروس بالفيديو والصور", "वीडियो और चित्र पाठ", "视频与图文课"),
    ("practice questions with feedback", "أسئلة تدريب مع تصحيح", "फ़ीडबैक वाले अभ्यास प्रश्न", "带反馈的练习题"),
    ("Unit Tests", "اختبارات الوحدات", "यूनिट टेस्ट", "单元测试"),
    ("INSIDE EVERY COURSE", "في كل مقرر", "हर कोर्स में", "每门课程都包含"),
    ("Everything a learner needs for the school year", "كل ما يحتاجه المتعلم للعام الدراسي", "स्कूल वर्ष के लिए विद्यार्थी की हर ज़रूरत", "一学年所需，尽在其中"),
    ("Each course follows the Cambridge stage unit by unit, so it fits what the class is doing at school.", "يتبع كل مقرر مرحلة كامبريدج وحدةً وحدة، فيوافق ما يدرسه الصف في المدرسة.", "हर कोर्स कैम्ब्रिज स्टेज को यूनिट-दर-यूनिट चलता है, इसलिए वह स्कूल की कक्षा के साथ चलता है।", "每门课程按剑桥年级逐单元编排，与学校课堂进度一致。"),
    ("A short video for every lesson. It stops to ask a question, so the learner thinks instead of just watching. Subtitles and a transcript are included.", "فيديو قصير لكل درس. يتوقف ليطرح سؤالًا، فيفكّر المتعلم بدل أن يكتفي بالمشاهدة. مع ترجمة نصية ونص مكتوب.", "हर पाठ के लिए एक छोटा वीडियो। वह रुककर सवाल पूछता है, ताकि विद्यार्थी सिर्फ़ देखे नहीं, सोचे भी। सबटाइटल और ट्रांसक्रिप्ट शामिल हैं।", "每节课一段短视频，中途会停下来提问，让学生思考而不只是观看。附字幕和文字稿。"),
    ("Read the lesson + lesson book", "اقرأ الدرس + كتاب الدروس", "पाठ पढ़ें + पाठ पुस्तिका", "图文讲义 + 单元课本"),
    ("The same lesson as illustrated notes, with “Your turn” questions and common mistakes – and a PDF book for every unit to print or revise from.", "الدرس نفسه في ملاحظات مصوّرة، مع أسئلة «دورك» والأخطاء الشائعة – وكتاب PDF لكل وحدة للطباعة أو المراجعة.", "वही पाठ चित्रों वाले नोट्स के रूप में, “आपकी बारी” प्रश्नों और आम गलतियों के साथ – और हर यूनिट की PDF पुस्तिका, छापने या दोहराने के लिए।", "同一节课的图文讲义，含“轮到你了”练习和常见错误；每个单元还有 PDF 课本，可打印或复习。"),
    ("Practice with instant feedback", "تدريب مع تصحيح فوري", "तुरंत फ़ीडबैक वाला अभ्यास", "即时反馈的练习"),
    ("Unit experiments", "تجارب الوحدات", "यूनिट प्रयोग", "单元实验"),
    ("Every Science unit ends with a hands-on experiment on screen: predict, plan a fair test, measure, conclude. A worksheet to print goes with it.", "تنتهي كل وحدة علوم بتجربة عملية على الشاشة: توقّع، خطّط لاختبار عادل، قِس، استنتج. ومعها ورقة عمل للطباعة.", "विज्ञान की हर यूनिट स्क्रीन पर एक प्रयोग से पूरी होती है: अनुमान, निष्पक्ष परीक्षण की योजना, माप, निष्कर्ष। साथ में छापने के लिए वर्कशीट।", "每个科学单元都以一个屏幕上的动手实验结束：预测、设计公平测试、测量、得出结论，并配有可打印的实验单。"),
    ("A test for every unit, marked by Camday – written answers too. Pass the stage to earn the certificate.", "اختبار لكل وحدة يصحّحه Camday – حتى الإجابات المكتوبة. اجتز المرحلة لتحصل على الشهادة.", "हर यूनिट का टेस्ट, जिसे Camday जाँचता है – लिखित उत्तर भी। स्टेज पास करके प्रमाणपत्र पाएँ।", "每个单元一次测试，由 Camday 批改，包括书面作答。通过整个年级即可获得证书。"),
    ("Exam papers", "أوراق الامتحان", "परीक्षा प्रश्नपत्र", "考试试卷"),
    ("End-of-stage and Checkpoint-style papers with a timer, so exam day is not the first time.", "أوراق نهاية المرحلة وبنمط Checkpoint مع مؤقّت، حتى لا يكون يوم الامتحان هو المرة الأولى.", "टाइमर के साथ स्टेज-अंत और Checkpoint शैली के प्रश्नपत्र, ताकि परीक्षा का दिन पहली बार न हो।", "带计时的期末试卷和 Checkpoint 风格试卷，让正式考试不再是第一次。"),
    ("Placement quiz", "اختبار تحديد المستوى", "प्लेसमेंट क्विज़", "分级小测"),
    ("A short quiz at sign-up shows which units of the stage before are not secure yet.", "اختبار قصير عند التسجيل يبيّن أي وحدات المرحلة السابقة لم تُتقن بعد.", "साइन अप के समय एक छोटा क्विज़ बताता है कि पिछली स्टेज की कौन-सी यूनिट अभी पक्की नहीं हैं।", "注册时的小测能看出上一年级哪些单元还没掌握牢。"),
    ("Tutor Camday and speaking", "Tutor Camday والمحادثة", "Tutor Camday और बोलने का अभ्यास", "Tutor Camday 与口语"),
    ("In the 1-year plan: an AI tutor that gives hints for any lesson, and a spoken conversation about each lesson.", "في خطة السنة: معلّم بالذكاء الاصطناعي يعطي تلميحات لأي درس، ومحادثة شفوية حول كل درس.", "1 साल के प्लान में: एक AI ट्यूटर जो किसी भी पाठ के लिए संकेत देता है, और हर पाठ पर बोलकर बातचीत।", "1 年方案包含：可为任何一课提供提示的 AI 导师，以及围绕每节课的口语对话。"),
    ("Open the course", "افتح المقرر", "कोर्स खोलें", "打开课程"),
    ("Preview", "معاينة", "झलक", "预览"),
    ("The preview opens the first topic of a unit: its lesson and practice. Every other lesson, the Unit Tests and the exam papers open when you create an account and choose a plan.", "تفتح المعاينة أول موضوع في الوحدة: درسه وتدريبه. بقية الدروس واختبارات الوحدات وأوراق الامتحان تُفتح عندما تنشئ حسابًا وتختار خطة.", "झलक में यूनिट की पहली विषय-वस्तु खुलती है: उसका पाठ और अभ्यास। बाकी सभी पाठ, यूनिट टेस्ट और परीक्षा प्रश्नपत्र खाता बनाकर प्लान चुनने पर खुलते हैं।", "预览会打开单元的第一个知识点：课和练习。其余课程、单元测试和考试试卷在创建账号并选择方案后开放。"),
    # home: how it works
    ("HOW IT WORKS", "كيف يعمل", "यह कैसे काम करता है", "如何开始"),
    ("Three steps to start", "ثلاث خطوات للبدء", "शुरू करने के तीन कदम", "三步开始学习"),
    ("Try it straight away", "جرّبه فورًا", "तुरंत आज़माएँ", "马上试用"),
    ("Choose a subject and stage above and open its first topic – no account needed. Watch and practice; your progress is kept on this device.", "اختر مادة ومرحلة في الأعلى وافتح أول موضوع – دون حاجة إلى حساب. شاهد وتدرّب؛ يُحفظ تقدّمك على هذا الجهاز.", "ऊपर विषय और स्टेज चुनें और उसकी पहली विषय-वस्तु खोलें – खाते की ज़रूरत नहीं। देखें और अभ्यास करें; आपकी प्रगति इसी डिवाइस पर रहती है।", "在上方选择学科和年级，打开第一个知识点，无需账号。观看并练习，进度保存在本设备上。"),
    ("Create an account and choose a plan", "أنشئ حسابًا واختر خطة", "खाता बनाएँ और प्लान चुनें", "创建账号并选择方案"),
    ("Your name and email, your stage and subjects. A short placement quiz helps you pick the right stage. A parent’s email is optional.", "اسمك وبريدك الإلكتروني ومرحلتك وموادك. اختبار قصير لتحديد المستوى يساعدك على اختيار المرحلة المناسبة. بريد ولي الأمر اختياري.", "आपका नाम और ईमेल, आपकी स्टेज और विषय। एक छोटा प्लेसमेंट क्विज़ सही स्टेज चुनने में मदद करता है। अभिभावक का ईमेल वैकल्पिक है।", "填写姓名和邮箱，选择年级和学科。分级小测帮你选对年级。家长邮箱可选填。"),
    ("Learn, keep your streak, pass the test", "تعلّم، حافظ على سلسلتك، اجتز الاختبار", "सीखें, स्ट्रीक बनाए रखें, टेस्ट पास करें", "学习、保持连续打卡、通过测试"),
    ("Lessons, practice and a Unit Test for every topic. Learn a little every day to grow your streak.", "دروس وتدريب واختبار وحدة لكل موضوع. تعلّم قليلًا كل يوم لتزيد سلسلتك.", "हर विषय-वस्तु के लिए पाठ, अभ्यास और यूनिट टेस्ट। स्ट्रीक बढ़ाने के लिए रोज़ थोड़ा सीखें।", "每个知识点都有课、练习和单元测试。每天学一点，让连续打卡不断增长。"),
    ("Create a free account", "أنشئ حسابًا مجانيًا", "मुफ़्त खाता बनाएँ", "创建免费账号"),
    ("See prices", "عرض الأسعار", "शुल्क देखें", "查看价格"),
    # home: questions
    ("Questions", "أسئلة شائعة", "सवाल", "常见问题"),
    ("Who is Camday for?", "لمن Camday؟", "Camday किसके लिए है?", "Camday 适合谁？"),
    ("Learners aged about 5–14 following Cambridge Primary or Lower Secondary Science, Mathematics or English (Stages 1 to 9), at an international or bilingual school or studying at home.", "للمتعلمين من نحو 5 إلى 14 سنة الذين يدرسون علوم أو رياضيات أو إنجليزية كامبريدج الابتدائية أو الإعدادية (المراحل 1 إلى 9)، في مدرسة دولية أو ثنائية اللغة أو في البيت.", "लगभग 5–14 वर्ष के विद्यार्थी जो कैम्ब्रिज प्राइमरी या लोअर सेकेंडरी विज्ञान, गणित या अंग्रेज़ी (स्टेज 1 से 9) पढ़ते हैं, अंतरराष्ट्रीय या द्विभाषी स्कूल में या घर पर।", "适合约 5–14 岁、在国际学校或双语学校或在家学习剑桥小学或初中科学、数学、英语（1 至 9 年级）的学生。"),
    ("Do I need an account?", "هل أحتاج إلى حساب؟", "क्या मुझे खाता चाहिए?", "需要账号吗？"),
    ("Not to look around: from the home page you can open the first lesson of Unit 1 or Unit 3 of any course, with its practice. A free account opens the whole of Units 1 and 3 of your stage in all three subjects, with their tests, and Sets A and B of the Progress Check and Checkpoint papers (or Papers 1 and 2). A plan opens every unit and all the papers of your subjects.", "ليس للتصفح: من الصفحة الرئيسية يمكنك فتح أول درس في الوحدة 1 أو الوحدة 3 من أي مقرر، مع تدريبه. الحساب المجاني يفتح الوحدتين 1 و3 كاملتين من مرحلتك في المواد الثلاث، مع اختباراتهما، والمجموعتين A وB من أوراق Progress Check وCheckpoint (أو الورقتين 1 و2). والخطة تفتح كل الوحدات وكل أوراق موادك.", "देखने-परखने के लिए नहीं: होम पेज से आप किसी भी कोर्स की यूनिट 1 या यूनिट 3 का पहला पाठ उसके अभ्यास के साथ खोल सकते हैं। मुफ़्त खाता आपकी स्टेज के तीनों विषयों में पूरी यूनिट 1 और 3 उनके टेस्ट के साथ, और Progress Check तथा Checkpoint के सेट A और B (या प्रश्नपत्र 1 और 2) खोलता है। प्लान सभी यूनिट और आपके विषयों के सभी प्रश्नपत्र खोलता है।", "随便看看不需要：在首页即可打开任何课程第1单元或第3单元的第一课及其练习。免费账号可打开本年级三门学科的整个第1单元和第3单元（含测试），以及 Progress Check 和 Checkpoint 的 A、B 两套试卷（或试卷 1 和 2）。学习方案可打开全部单元和所选学科的全部试卷。"),
    ("Which stage should I choose?", "أي مرحلة أختار؟", "मुझे कौन-सी स्टेज चुननी चाहिए?", "应该选哪个年级？"),
    ("The stage your school year is studying. When you sign up you can take a short quiz on the stage before, per subject, and see which units are not secure yet.", "المرحلة التي يدرسها صفّك هذا العام. عند التسجيل يمكنك إجراء اختبار قصير عن المرحلة السابقة لكل مادة لترى أي الوحدات لم تُتقن بعد.", "वह स्टेज जो आपकी कक्षा इस साल पढ़ रही है। साइन अप करते समय आप हर विषय में पिछली स्टेज का छोटा क्विज़ दे सकते हैं और देख सकते हैं कि कौन-सी यूनिट अभी पक्की नहीं हैं।", "选择你本学年在学校学习的年级。注册时可以按学科做一次上一年级的小测，看看哪些单元还没掌握牢。"),
    ("Can I study more than one stage?", "هل يمكنني دراسة أكثر من مرحلة؟", "क्या मैं एक से ज़्यादा स्टेज पढ़ सकता हूँ?", "可以同时学多个年级吗？"),
    ("One learner account studies one stage at a time, in one, two or all three subjects. When 70% of its practice is done and 70% of its Unit Tests are passed, you can move on to another stage. Every practice question counts, except the optional ones in English: Reading and Extra in Stages 6 to 9, and the grammar game in Stages 1 and 2.", "حساب المتعلم الواحد يدرس مرحلة واحدة في كل مرة، في مادة أو مادتين أو المواد الثلاث. عند إنجاز 70% من التدريب واجتياز 70% من اختبارات الوحدات يمكنك الانتقال إلى مرحلة أخرى. تُحتسب كل أسئلة التدريب ما عدا الأسئلة الاختيارية في الإنجليزية: قسما Reading والإضافي (Extra) في المراحل 6 إلى 9، ولعبة القواعد في المرحلتين 1 و2.", "एक विद्यार्थी खाता एक समय में एक स्टेज पढ़ता है, एक, दो या तीनों विषयों में। जब उसका 70% अभ्यास पूरा हो और 70% यूनिट टेस्ट पास हों, तब आप दूसरी स्टेज पर जा सकते हैं। अभ्यास का हर प्रश्न गिना जाता है, सिवाय अंग्रेज़ी के वैकल्पिक प्रश्नों के: स्टेज 6 से 9 में Reading और Extra (अतिरिक्त), और स्टेज 1 और 2 में व्याकरण का खेल।", "一个学习者账号一次学习一个年级，可选一门、两门或全部三门学科。完成 70% 的练习并通过 70% 的单元测试后，可以进入其他年级。所有练习题都计入，只有英语的选做题不计入：6 至 9 年级的 Reading 和 Extra（附加），以及 1、2 年级的语法游戏。"),
    ("Is it a subscription?", "هل هو اشتراك متجدد؟", "क्या यह सब्सक्रिप्शन है?", "是订阅制吗？"),
    ("No. You pay once for 6 months or for 1 year, for one, two or all three subjects of your stage. Nothing renews by itself. When the plan ends the course closes; your progress is kept, and you can renew at any time.", "لا. تدفع مرة واحدة عن 6 أشهر أو عن سنة، لمادة أو مادتين أو المواد الثلاث في مرحلتك. لا شيء يتجدد تلقائيًا. عند انتهاء الخطة يُغلق المقرر؛ يُحفظ تقدّمك ويمكنك التجديد في أي وقت.", "नहीं। आप अपनी स्टेज के एक, दो या तीनों विषयों के लिए 6 महीने या 1 साल का एक बार भुगतान करते हैं। कुछ भी अपने-आप नवीनीकृत नहीं होता। प्लान खत्म होने पर कोर्स बंद हो जाता है; आपकी प्रगति सुरक्षित रहती है और आप कभी भी नवीनीकरण कर सकते हैं।", "不是。你为本年级的一门、两门或全部三门学科一次性支付 6 个月或 1 年的费用，不会自动续费。方案到期后课程关闭，学习进度会保留，随时可以续费。"),
    ("What is the difference between the two plans?", "ما الفرق بين الخطتين؟", "दोनों प्लान में क्या अंतर है?", "两种方案有什么区别？"),
    ("Both open everything in the course: lessons, notes, practice, Unit Tests and exam papers, and the experiments and lesson books where a course has them. The 1-year plan costs 30% less than two 6-month plans and adds Tutor Camday – an AI tutor you can ask about any lesson – and, in English, speaking practice with the Tutor.", "كلتاهما تفتحان كل ما في المقرر: الدروس والملاحظات والتدريب واختبارات الوحدات وأوراق الامتحان، والتجارب وكتب الدروس في المقررات التي تتضمنها. خطة السنة أقل بـ30% من خطتي 6 أشهر وتضيف Tutor Camday – معلّم بالذكاء الاصطناعي تسأله عن أي درس – وفي الإنجليزية تدريب المحادثة مع المعلّم.", "दोनों में कोर्स का सब कुछ खुलता है: पाठ, नोट्स, अभ्यास, यूनिट टेस्ट और परीक्षा प्रश्नपत्र, और जिन कोर्सों में हैं वहाँ प्रयोग और पाठ पुस्तिकाएँ भी। 1 साल का प्लान दो 6-महीने के प्लान से 30% सस्ता है और इसमें Tutor Camday – एक AI ट्यूटर जिससे आप किसी भी पाठ के बारे में पूछ सकते हैं – और अंग्रेज़ी में ट्यूटर के साथ बोलने का अभ्यास भी है।", "两种方案都开放课程的全部内容：课程、图文讲义、练习、单元测试和考试试卷，以及部分课程配有的实验和单元课本。1 年方案比两个 6 个月方案便宜 30%，并增加 Tutor Camday（可以就任何一课提问的 AI 导师），英语课程还可与导师练习口语。"),
    ("What is Tutor Camday?", "ما هو Tutor Camday؟", "Tutor Camday क्या है?", "Tutor Camday 是什么？"),
    ("An AI tutor inside the course, in the 1-year plan. It knows the lesson you are on, gives a hint first and helps you reach the answer yourself. It is closed during tests. In English lessons you can also speak with the Tutor: a short conversation, with feedback. A parent allows the AI first; from 16 the learner decides.", "معلّم بالذكاء الاصطناعي داخل المقرر، ضمن خطة السنة. يعرف الدرس الذي تدرسه، يعطي تلميحًا أولًا ويساعدك على الوصول إلى الإجابة بنفسك. يُغلق أثناء الاختبارات. وفي دروس الإنجليزية يمكنك أيضًا التحدث مع المعلّم: حوار قصير مع ملاحظات. يسمح ولي الأمر بالذكاء الاصطناعي أولًا، ومن سن 16 يقرّر المتعلّم بنفسه.", "कोर्स के अंदर एक AI ट्यूटर, 1 साल के प्लान में। वह जानता है कि आप किस पाठ पर हैं, पहले संकेत देता है और खुद उत्तर तक पहुँचने में मदद करता है। टेस्ट के दौरान वह बंद रहता है। अंग्रेज़ी के पाठों में आप ट्यूटर से बोलकर बात भी कर सकते हैं: एक छोटी बातचीत, फ़ीडबैक के साथ। पहले अभिभावक AI की अनुमति देते हैं; 16 साल से विद्यार्थी खुद तय करता है।", "课程内置的 AI 导师，包含在 1 年方案中。它知道你正在学的课，先给提示，帮助你自己得出答案。测试期间不可使用。在英语课上还可以与导师练习口语：一段简短的对话，并提供反馈。需先由家长允许使用 AI；满 16 岁由学习者自己决定。"),
    ("Will my parents know how I am doing?", "هل سيعرف والداي مستواي؟", "क्या मेरे माता-पिता को मेरी प्रगति पता चलेगी?", "家长能了解我的学习情况吗？"),
    ("If you add a parent’s email when you sign up (it is optional), we send them a short email when you finish a unit. You can add or remove it any time in Settings.", "إذا أضفت بريد ولي الأمر عند التسجيل (وهو اختياري) نرسل إليه رسالة قصيرة عند إنهائك وحدة. يمكنك إضافته أو حذفه في أي وقت من الإعدادات.", "यदि आप साइन अप के समय अभिभावक का ईमेल जोड़ते हैं (यह वैकल्पिक है), तो यूनिट पूरी होने पर हम उन्हें एक छोटा ईमेल भेजते हैं। आप इसे सेटिंग्स में कभी भी जोड़ या हटा सकते हैं।", "如果注册时填写了家长邮箱（可选），你每完成一个单元，我们会给家长发一封简短的邮件。可随时在设置中添加或删除。"),
    ("How are Unit Tests marked?", "كيف تُصحَّح اختبارات الوحدات؟", "यूनिट टेस्ट कैसे जाँचे जाते हैं?", "单元测试如何批改？"),
    ("Multiple-choice, diagram and data questions are marked automatically. If the family allows the AI, it marks longer written answers first. The Camday teaching team marks the rest, and you get a notification when it is done.", "أسئلة الاختيار من متعدد والرسوم والبيانات تُصحَّح آليًا. إذا سمحت الأسرة بالذكاء الاصطناعي فإنه يصحّح الإجابات الطويلة أولًا. ويصحّح فريق التدريس في Camday الباقي، ويصلك إشعار عند الانتهاء.", "बहुविकल्पी, चित्र और डेटा वाले प्रश्न अपने-आप जाँचे जाते हैं। परिवार AI की अनुमति दे तो लंबे लिखित उत्तर पहले AI जाँचता है। बाकी Camday शिक्षण टीम जाँचती है, और पूरा होने पर आपको सूचना मिलती है।", "选择题、图表题和数据题自动批改。如果家庭允许使用 AI，较长的书面作答先由 AI 批改。其余由 Camday 教学团队批改，完成后会通知你。"),
    ("Can I delete my data?", "هل يمكنني حذف بياناتي؟", "क्या मैं अपना डेटा हटा सकता हूँ?", "可以删除我的数据吗？"),
    ("Yes. In Settings you can download everything we hold about you or delete your account, which removes all your learning records.", "نعم. من الإعدادات يمكنك تنزيل كل ما نحتفظ به عنك أو حذف حسابك، وهو ما يزيل كل سجلات تعلّمك.", "हाँ। सेटिंग्स में आप अपने बारे में रखी सारी जानकारी डाउनलोड कर सकते हैं या खाता हटा सकते हैं, जिससे आपके सभी अध्ययन रिकॉर्ड मिट जाते हैं।", "可以。在设置中可以下载我们保存的全部个人数据，或删除账号，这会清除所有学习记录。"),
    # prices
    ("PLANS", "الخطط", "प्लान", "方案"),
    ("Two plans. One payment.", "خطتان. دفعة واحدة.", "दो प्लान। एक भुगतान।", "两种方案，一次付清。"),
    ("Choose 6 months or 1 year. You pay once for the plan – there is no automatic renewal. When a plan ends the course closes and your progress is kept for when you renew.", "اختر 6 أشهر أو سنة. تدفع مرة واحدة عن الخطة – لا تجديد تلقائي. عند انتهاء الخطة يُغلق المقرر ويُحفظ تقدّمك إلى أن تجدّد.", "6 महीने या 1 साल चुनें। प्लान के लिए एक बार भुगतान – अपने-आप नवीनीकरण नहीं होता। प्लान खत्म होने पर कोर्स बंद हो जाता है और आपकी प्रगति नवीनीकरण तक सुरक्षित रहती है।", "选择 6 个月或 1 年。方案一次付清，不会自动续费。方案到期后课程关闭，学习进度会保留到续费时。"),
    ("Free", "مجاني", "मुफ़्त", "免费"),
    ("Everything in these units: films, notes, practice, games and tests", "كل ما في هاتين الوحدتين: الفيديوهات والملاحظات والتدريب والألعاب والاختبارات", "इन यूनिट का सब कुछ: वीडियो, नोट्स, अभ्यास, खेल और टेस्ट", "这两个单元的全部内容：视频、笔记、练习、游戏和测试"),
    ("Learning streak and progress", "سلسلة التعلّم والتقدّم", "लर्निंग स्ट्रीक और प्रगति", "连续打卡与学习进度"),
    ("Start free", "ابدأ مجانًا", "मुफ़्त शुरू करें", "免费开始"),
    ("6 months · Basic", "6 أشهر · أساسية", "6 महीने · बेसिक", "6 个月 · 基础版"),
    ("1 year · with Tutor", "سنة · مع المعلّم", "1 साल · ट्यूटर के साथ", "1 年 · 含导师"),
    ("One, two or all three subjects of your stage", "مادة أو مادتان أو المواد الثلاث في مرحلتك", "आपकी स्टेज के एक, दो या तीनों विषय", "本年级的一门、两门或全部三门学科"),
    ("**Lesson videos** for every unit that stop to ask questions", "**فيديوهات الدروس** لكل وحدة، تتوقف لتطرح الأسئلة", "हर यूनिट के **पाठ वीडियो**, जो रुककर सवाल पूछते हैं", "每个单元的**教学视频**，中途停下来提问"),
    ("**“Read the lesson” notes**, and a printable **lesson book (PDF)** from Stage 3 (English: from Stage 6)", "**ملاحظات «اقرأ الدرس»**، و**كتاب دروس (PDF)** قابل للطباعة من المرحلة 3 (الإنجليزية: من المرحلة 6)", "**“पाठ पढ़ें” नोट्स**, और स्टेज 3 से छापने योग्य **पाठ पुस्तिका (PDF)** (अंग्रेज़ी: स्टेज 6 से)", "**图文讲义**，以及 3 年级起可打印的**单元课本（PDF）**（英语：6 年级起）"),
    ("**Practice** for every topic with instant feedback, hints and * Advanced questions", "**تدريب** لكل موضوع مع تصحيح فوري وتلميحات وأسئلة * متقدمة", "हर विषय-वस्तु का **अभ्यास**, तुरंत फ़ीडबैक, संकेत और * उन्नत प्रश्नों के साथ", "每个知识点的**练习**，含即时反馈、提示和 * 进阶题"),
    ("**Unit experiments** (Science), with a worksheet to print from Stage 3", "**تجارب الوحدات** (العلوم)، مع ورقة عمل للطباعة من المرحلة 3", "**यूनिट प्रयोग** (विज्ञान), स्टेज 3 से छापने के लिए वर्कशीट के साथ", "**单元实验**（科学），3 年级起配可打印实验单"),
    ("**Unit Tests** marked by Camday, and end-of-stage / **Checkpoint-style papers**", "**اختبارات الوحدات** يصحّحها Camday، وأوراق نهاية المرحلة / **بنمط Checkpoint**", "Camday द्वारा जाँचे गए **यूनिट टेस्ट**, और स्टेज-अंत / **Checkpoint शैली के प्रश्नपत्र**", "由 Camday 批改的**单元测试**，以及期末 / **Checkpoint 风格试卷**"),
    ("Word games (Stages 1 to 5), daily streak, **progress report** and a **certificate**", "ألعاب الكلمات (المراحل 1 إلى 5)، سلسلة يومية، **تقرير التقدّم** و**شهادة**", "शब्द खेल (स्टेज 1 से 5), दैनिक स्ट्रीक, **प्रगति रिपोर्ट** और **प्रमाणपत्र**", "单词游戏（1 至 5 年级）、每日打卡、**学习报告**和**证书**"),
    ("Move on to the next stage at 70 %", "الانتقال إلى المرحلة التالية عند 70 %", "70 % पर अगली स्टेज में जाएँ", "达到 70 % 即可进入下一年级"),
    ("Choose 6 months", "اختر 6 أشهر", "6 महीने चुनें", "选择 6 个月"),
    ("Best value · save 30%", "أفضل قيمة · وفّر 30%", "सबसे किफ़ायती · 30% बचत", "最划算 · 省 30%"),
    ("Everything in the 6-month plan, for 12 months", "كل ما في خطة 6 أشهر، لمدة 12 شهرًا", "6-महीने के प्लान का सब कुछ, 12 महीने के लिए", "6 个月方案的全部内容，为期 12 个月"),
    ("**Tutor Camday**: ask the AI tutor about any lesson, once the family allows the AI – it gives hints first, never just the answer", "**Tutor Camday**: اسأل المعلّم الذكي عن أي درس بعد أن تسمح الأسرة بالذكاء الاصطناعي – يعطي التلميحات أولًا ولا يكتفي بالإجابة", "**Tutor Camday**: परिवार के AI की अनुमति देने के बाद किसी भी पाठ के बारे में AI ट्यूटर से पूछें – वह पहले संकेत देता है, सीधे उत्तर नहीं", "**Tutor Camday**：家庭允许使用 AI 后，可就任何一课向 AI 导师提问，它先给提示，而不是直接给答案"),
    ("**Speaking with the Tutor**: a spoken conversation about each English lesson, with feedback", "**المحادثة مع المعلّم**: حوار شفوي حول كل درس من دروس الإنجليزية مع ملاحظات", "**ट्यूटर के साथ बोलना**: अंग्रेज़ी के हर पाठ पर बोलकर बातचीत, फ़ीडबैक के साथ", "**与导师口语练习**：围绕每节英语课的口语对话，并有反馈"),
    ("**30% off** compared with two 6-month plans", "**خصم 30%** مقارنةً بخطتي 6 أشهر", "दो 6-महीने के प्लान की तुलना में **30% छूट**", "比两个 6 个月方案**便宜 30%**"),
    ("Choose 1 year", "اختر سنة", "1 साल चुनें", "选择 1 年"),
    # log in and the first sign-up screen
    ("WELCOME BACK", "مرحبًا بعودتك", "वापसी पर स्वागत है", "欢迎回来"),
    ("Welcome back!", "مرحبًا بعودتك!", "वापसी पर स्वागत है!", "欢迎回来！"),
    ("Use the email and password of your Camday account.", "استخدم البريد الإلكتروني وكلمة المرور لحسابك في Camday.", "अपने Camday खाते का ईमेल और पासवर्ड इस्तेमाल करें।", "请使用 Camday 账号的邮箱和密码。"),
    ("Email", "البريد الإلكتروني", "ईमेल", "邮箱"),
    ("Password", "كلمة المرور", "पासवर्ड", "密码"),
    ("Forgotten your password?", "نسيت كلمة المرور؟", "पासवर्ड भूल गए?", "忘记密码？"),
    ("New to Camday?", "جديد في Camday؟", "Camday पर नए हैं?", "第一次使用 Camday？"),
    ("Your lessons, questions and progress in every subject are waiting for you.", "دروسك وأسئلتك وتقدّمك في كل مادة بانتظارك.", "हर विषय में आपके पाठ, प्रश्न और प्रगति आपका इंतज़ार कर रहे हैं।", "各学科的课程、题目和进度都在等你。"),
    ("Create your account", "أنشئ حسابك", "अपना खाता बनाएँ", "创建账号"),
    ("It takes a minute. You can start learning straight after.", "يستغرق دقيقة. يمكنك بدء التعلّم بعدها مباشرة.", "इसमें एक मिनट लगता है। उसके तुरंत बाद आप सीखना शुरू कर सकते हैं।", "只需一分钟，之后马上可以开始学习。"),
    ("Your full name", "اسمك الكامل", "आपका पूरा नाम", "你的全名"),
    ("Printed on your certificate. Only your first name is shown in the app.", "يُطبع على شهادتك. يظهر اسمك الأول فقط في التطبيق.", "आपके प्रमाणपत्र पर छपता है। ऐप में केवल आपका पहला नाम दिखता है।", "将印在证书上。应用内只显示名字。"),
    ("At least 8 characters.", "8 أحرف على الأقل.", "कम से कम 8 अक्षर।", "至少 8 个字符。"),
    ("Next", "التالي", "आगे", "下一步"),
    ("Already have an account?", "لديك حساب بالفعل؟", "पहले से खाता है?", "已有账号？"),
    ("Learn a little every day", "تعلّم قليلًا كل يوم", "रोज़ थोड़ा सीखें", "每天学一点"),
    ("Start free: Units 1 and 3 of your stage are open in all three subjects.", "ابدأ مجانًا: الوحدتان 1 و3 من مرحلتك مفتوحتان في المواد الثلاث.", "मुफ़्त शुरू करें: आपकी स्टेज की यूनिट 1 और 3 तीनों विषयों में खुली हैं।", "免费开始：本年级三门学科的第1单元和第3单元全部开放。"),
]

out = os.path.join(os.path.dirname(__file__), '..', 'web', 'i18n')
os.makedirs(out, exist_ok=True)
import sys; sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'i18n'))
from vi_public import VI
from app_a import ROWS as A
from app_b import ROWS as B
from app_policy import ROWS as POLICY
from app_family import ROWS as FAMILY
from app_home import ROWS as HOME
from app_exam import ROWS as EXAM
from app_signup import ROWS as SIGNUP
from patterns import PATTERNS
from vi_app import ROWS as VI_APP
assert len(VI) == len(ROWS), (len(VI), len(ROWS))
ALL = [(r[0], v, r[1], r[2], r[3]) for r, v in zip(ROWS, VI)] + A + B + POLICY + FAMILY + HOME + EXAM + SIGNUP + PATTERNS   # (English, vi, ar, hi, zh)
seen = {}
for r in ALL:
    assert len(r) == 5 and all(x and x == x.strip() for x in r), r[0][:50]   # the page looks a text up without the spaces around it ("Still to do: " was never found)
    assert r[0] not in seen or seen[r[0]] == r, 'listed twice with different translations: ' + r[0][:60]
    seen[r[0]] = r
again = [en for en, _ in VI_APP if en in seen]; assert not again and len({en for en, _ in VI_APP}) == len(VI_APP), ('already translated elsewhere', again[:5])
for i, lang in enumerate(('vi', 'ar', 'hi', 'zh'), 1):
    t, p = {}, []
    for en, tr in [(r[0], r[i]) for r in seen.values()] + (VI_APP if lang == 'vi' else []):
        assert en.count('**') == tr.count('**'), (lang, en[:40])
        if '{}' in en or '{t}' in en:
            slots = en.count('{}') + en.count('{t}'); tr = tr.replace('{t}', '{}')
            assert tr.count('{') <= slots, (lang, en[:50], tr[:50])   # no invented placeholder (a singular may drop its number)
            p.append([en, tr])
        else: t[en] = tr
    p.sort(key=lambda x: -len(x[0]))   # longer templates first, so "Unit {} · {t}" wins over "Unit {}"
    json.dump({'t': t, 'p': p}, open(os.path.join(out, lang + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(seen), 'texts ×', 4, 'languages, and', len(VI_APP), 'for Vietnamese only')
