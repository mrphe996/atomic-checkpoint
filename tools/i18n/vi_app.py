"""Vietnamese for the screens that are seen less often: English ⇒ Vietnamese, one line each ({} a number, {t} any words, as in patterns.py).
A text with an English noun in the middle of the sentence stays English, or puts the noun after a colon: never half and half (ONE-LANG-01).
shortcut: Vietnamese only, the other languages show English here; a text moves to app_*.py with five columns when visitors in those languages need it."""
TEXT = """
# loading, words, header
This {t} did not load. ⇒ Phần này chưa tải được.
Units 1 and 3 open with a free account, the other units with a plan. ⇒ Tài khoản miễn phí mở Unit 1 và 3, các unit khác mở khi có gói học.
This is part of a course you have not opened yet. ⇒ Phần này thuộc một khoá học bạn chưa mở.
Earth and Space ⇒ Trái Đất và vũ trụ
Earth and space ⇒ Trái Đất và vũ trụ
Switch to light mode ⇒ Chuyển sang nền sáng
Light mode ⇒ Nền sáng
How to earn XP ⇒ Cách nhận XP
Watch a lesson video to the end ⇒ Xem hết một video bài học
Answer a pause question right first time ⇒ Trả lời đúng ngay lần đầu một câu hỏi giữa chừng
Get a practice question right first time ⇒ Làm đúng ngay lần đầu một câu luyện tập
Pass a Unit Test ⇒ Đạt một bài kiểm tra Unit
Each question earns XP once. Question Bank practice counts too, unless you have already done that question. Review gives no XP: a question done again, or a new one in a lesson you have finished. ⇒ Mỗi câu chỉ tính XP một lần. Luyện trong Ngân hàng câu hỏi cũng được tính, trừ câu bạn đã làm. Ôn lại không có XP: làm lại câu cũ, hoặc làm câu mới trong bài đã học xong.
What levels are for ⇒ Cấp độ để làm gì
Levels show how much you have practised. Each one needs a little more XP than the one before. They lock nothing: Progress Check papers are open from the first day. ⇒ Cấp độ cho biết bạn đã luyện tập nhiều đến đâu. Cấp sau cần nhiều XP hơn cấp trước một chút. Cấp độ không khoá phần nào: đề Progress Check mở từ ngày đầu.
See my progress ⇒ Xem tiến độ của tôi
Got it ⇒ Đã hiểu
Without an account lessons 1.1 and 3.1 of every course are open. A free account opens Units 1 and 3 and the first two sets of exam papers. A plan opens every unit and all the papers. ⇒ Chưa có tài khoản thì bài 1.1 và 3.1 của mọi khoá đều mở. Tài khoản miễn phí mở Unit 1, Unit 3 và hai bộ đề đầu tiên. Gói học mở mọi unit và mọi đề.
Your free account opens Units 1 and 3 of your stage. A plan opens every unit and the study tools. ⇒ Tài khoản miễn phí mở Unit 1 và 3 trong Stage của bạn. Gói học mở mọi unit và các công cụ học tập.
I'm stuck on this question: "{t}". What I tried: ⇒ Em chưa làm được câu này: "{}". Em đã thử:
Admin console ⇒ Trang quản trị
Camday — home ⇒ Camday, trang chủ
TEST environment – for trying the course only. Data may be reset at any time. ⇒ Đây là trang thử, chỉ để dùng thử khoá học. Dữ liệu có thể bị đặt lại bất cứ lúc nào.
Grammar · {t} ⇒ Ngữ pháp · {}
End of Unit Test {} · paper ⇒ End of Unit Test {} · đề in
Could not open that unit. ⇒ Chưa mở được unit này.
ESL Stage ⇒ ESL Stage
Maths Stage ⇒ Toán Stage
Show all my courses ({}) ⇒ Hiện tất cả khoá học của tôi ({})
Show fewer ⇒ Thu gọn
This course is being reviewed by the Camday teaching team and is not open yet. ⇒ Đội ngũ giáo viên Camday đang duyệt khoá này nên chưa mở.
Cambridge {t} – coming soon ⇒ Cambridge {}: sắp ra mắt
Lessons, practice, Unit Tests and Checkpoint papers for this course open here once the review is finished. Your Science courses stay open as usual. ⇒ Bài học, luyện tập, bài kiểm tra Unit và đề Checkpoint của khoá này sẽ mở khi duyệt xong. Các khoá Khoa học của bạn vẫn học bình thường.
Back to Cambridge {t} ⇒ Quay lại Cambridge {}
Cambridge {t} is coming soon. ⇒ Cambridge {} sắp ra mắt.
Opening Cambridge {t} ⇒ Đang mở Cambridge {}
Now studying Cambridge {t} ⇒ Đang học Cambridge {}
Units 1 and 3 free ⇒ Unit 1 và 3 miễn phí
Show less ⇒ Thu gọn
All done ⇒ Đã xong hết
This account has no learner profile. ⇒ Tài khoản này không có hồ sơ học sinh.
Open Staff ⇒ Mở trang nhân viên
Good morning ⇒ Chào buổi sáng
Good afternoon ⇒ Chào buổi chiều
Good evening ⇒ Chào buổi tối
Learning as a guest ⇒ Đang học với tư cách khách
Lessons 1.1 and 3.1 of every course are open, and your progress is kept on this device only. Sign up free to save it and open Units 1 and 3. ⇒ Bài 1.1 và 3.1 của mọi khoá đang mở, tiến độ chỉ lưu trên máy này. Đăng ký miễn phí để lưu tiến độ và mở Unit 1, Unit 3.
The plan has ended, or nobody studied for a year. Renew it to carry on: your progress is kept, and Units 1 and 3 stay open. ⇒ Gói học đã hết, hoặc tài khoản không học trong một năm. Gia hạn để học tiếp: tiến độ vẫn được giữ, Unit 1 và 3 vẫn mở.
Resume at {t} ⇒ Học tiếp từ {}
Passed — well done! Your first-pass score counts towards the leaderboard. ⇒ Đã đạt, giỏi lắm! Điểm của lần đạt đầu tiên được tính vào bảng xếp hạng.
Unlocks when you finish every {t} and {t} question in this unit · {} minutes · pass above 70%. ⇒ Mở khi bạn học xong mọi bài và làm xong mọi câu cần làm của unit · {2} phút · đạt trên 70%.
Full leaderboard ⇒ Xem cả bảng xếp hạng
No ranked learners yet – pass a Unit Test to appear here. ⇒ Chưa có ai trên bảng. Đạt một bài kiểm tra Unit để có tên ở đây.
Sign up free to join the leaderboard. ⇒ Đăng ký miễn phí để vào bảng xếp hạng.
Redo {} question you got wrong ⇒ Làm lại {} câu bạn làm sai
Every unit is at 80% or more – keep it fresh with mock papers. ⇒ Mọi unit đều từ 80% trở lên. Giữ phong độ bằng các đề thi thử.
Week {}: mock papers and your weakest topics ⇒ Tuần {}: làm đề thi thử và ôn những phần còn yếu
The estimate could not load. ⇒ Chưa tải được phần dự đoán.
Fixed ⇒ Đã sửa được
The gap practice comes with the full course ⇒ Phần luyện chỗ còn hổng nằm trong khoá học đầy đủ
Remove {t} ⇒ Xoá {}
Class test: {t} ⇒ Bài kiểm tra của lớp: {}
Homework: {t}Unit {} ⇒ Bài tập về nhà: {}Unit {}
All units ⇒ Mọi unit
This link no longer works. ⇒ Đường dẫn này không còn dùng được.
Grammar video: {t} ⇒ Video ngữ pháp: {}
From the lesson {} video · {t} ⇒ Trích video bài {} · {}
Lab + home ⇒ Thí nghiệm ảo và ở nhà
Lab ✓ · try it at home ⇒ Thí nghiệm ảo ✓ · thử làm ở nhà
Virtual lab + at home ⇒ Thí nghiệm ảo và ở nhà
Printed ⇒ Đã in
This {t} opens with a free account ⇒ Phần này mở khi có tài khoản miễn phí
You passed this Unit Test. You can sit it again to practise – your first pass is what counts. ⇒ Bạn đã đạt bài kiểm tra này. Bạn có thể làm lại để luyện; điểm của lần đạt đầu tiên mới được tính.
The notes and the PDF of this unit open with a plan. ⇒ Bài đọc và tệp PDF của unit này mở khi có gói học.
This film is about “{t}”. Its grammar belongs to this lesson too: {t}. The new words of lesson {} are on the card before the film; its reading is under the film. ⇒ Video này nói về “{}”. Ngữ pháp của video cũng thuộc bài này: {}. Từ mới của bài {} ở thẻ trước video, bài đọc ở dưới video.
This film is about “{t}”: more English for Stage {}. The new words of lesson {} are on the card before the film; its reading and grammar are under the film. ⇒ Video này nói về “{}”: học thêm tiếng Anh cho Stage {}. Từ mới của bài {} ở thẻ trước video, bài đọc và ngữ pháp ở dưới video.
Say “{t}” ⇒ Đọc to “{}”
On the screen: ⇒ Trên màn hình:
More words open after the next ⇒ Lời thoại tiếp theo mở ra sau
Tap ☆ to keep a word in My word book, so you can practise it later. ⇒ Chạm ☆ để lưu từ vào Sổ từ của tôi và luyện lại sau.
Tap ⇒ Chạm
Listen: ⇒ Nghe:
Which line is the first one that is wrong? ⇒ Dòng nào sai đầu tiên?
Check each line in turn. Does it follow from the line before it? ⇒ Kiểm tra lần lượt từng dòng. Dòng này có đúng từ dòng trước không?
Line ⇒ Dòng
Line {} is correct. Read on. ⇒ Dòng {} đúng. Đọc tiếp nhé.
This line is wrong, but the mistake starts earlier. ⇒ Dòng này sai, nhưng lỗi bắt đầu từ dòng trước đó.
What we know ⇒ Điều đã biết
What we need ⇒ Điều cần tìm
Why it is wrong: ⇒ Vì sao sai:
The first wrong line: ⇒ Dòng sai đầu tiên:
This book is not available yet. ⇒ Sách này chưa có.
Page of the book file ⇒ Trang trong tệp sách
Lesson pages ({t}) ⇒ Trang của bài ({})
Outside this lesson's pages ⇒ Ngoài các trang của bài này
Lesson pages ⇒ Trang của bài
Zoom out ⇒ Thu nhỏ
Zoom in ⇒ Phóng to
Read page {}. ⇒ Đọc trang {}.
Read pages {}. ⇒ Đọc trang {}.
Parts of this lesson ⇒ Các phần của bài học
Next steps ⇒ Bước tiếp theo
document read ⇒ đã đọc tài liệu
Read the document, then practise ⇒ Đọc tài liệu rồi luyện tập
Open the document ⇒ Mở tài liệu
Answer the check questions in the lesson first. ⇒ Hãy trả lời các câu hỏi trong bài trước.
Start practice ⇒ Bắt đầu luyện tập
In Practice, “Review the PDF” opens the document again and keeps your answers. ⇒ Trong phần Luyện tập, nút “Xem lại PDF” mở lại tài liệu và vẫn giữ câu trả lời của bạn.
Yes! ⇒ Đúng rồi!
See “{t}” in a sentence ⇒ Xem “{}” trong câu
Go to section ⇒ Đến phần
PDF pages {}–{} ⇒ Trang PDF {}–{}
Check questions {}/{} ⇒ Câu hỏi trong bài {}/{}
Read the PDF ⇒ Đọc PDF
In this lesson you will learn to ⇒ Trong bài này bạn sẽ học cách
Watch the video lesson ⇒ Xem video bài học
Lesson {} finished. What next? You choose the order. ⇒ Đã học xong bài {}. Làm gì tiếp? Bạn chọn thứ tự.
You finished this lesson before it had these check questions. Try them if you like: the lesson stays finished. ⇒ Bạn đã học xong bài này trước khi có các câu hỏi này. Làm thử nếu bạn muốn: bài vẫn tính là xong.
You finished this lesson before it had this check question. Try it if you like: the lesson stays finished. ⇒ Bạn đã học xong bài này trước khi có câu hỏi này. Làm thử nếu bạn muốn: bài vẫn tính là xong.
Read the lesson notes ⇒ Đọc bài học
The whole unit, on screen – opens at this lesson ⇒ Cả unit trên màn hình, mở đúng ở bài này
The {} required questions unlock the next lesson · {} in 4 levels ⇒ {} câu bắt buộc mở bài tiếp theo · {} câu ở 4 mức
The Core questions unlock the next lesson ⇒ Làm xong câu cơ bản là mở bài tiếp theo
You have answered every check question. ⇒ Bạn đã trả lời hết các câu hỏi trong bài.
Lesson finished – well done! ⇒ Đã học xong bài, giỏi lắm!
I have finished this lesson ⇒ Tôi đã học xong bài này
done ⇒ xong
Extra film: ⇒ Video thêm:
You used the word “{t}”. Good. ⇒ Bạn đã dùng từ “{}”. Tốt lắm.
Try a longer answer next time. ⇒ Lần sau thử trả lời dài hơn nhé.
Words to try next time: ⇒ Từ nên thử dùng lần sau:
You have not finished the virtual lab yet. ⇒ Bạn chưa làm xong thí nghiệm ảo.
Finish the experiment to complete this topic. ⇒ Làm xong thí nghiệm để hoàn thành chủ đề này.
One step ⇒ Một bước
Multi-step ⇒ Nhiều bước
Open problem ⇒ Câu hỏi mở
More practice ⇒ Luyện thêm
Try {t} ⇒ Thử {}
Done {}/{} reading tasks ⇒ Đã làm {}/{} bài đọc
Experiment room · do the virtual lab, then try it at home ⇒ Phòng thí nghiệm · làm thí nghiệm ảo, rồi thử ở nhà
Finish the virtual lab to complete this topic. ⇒ Làm xong thí nghiệm ảo để hoàn thành chủ đề này.
The experiments for {} are locked ⇒ Thí nghiệm của bài {} đang khoá
Work like a scientist: predict, change one thing, measure, record and conclude. Do the virtual lab here, then try the real experiment at home with an adult. ⇒ Làm như một nhà khoa học: dự đoán, thay đổi một yếu tố, đo, ghi lại và kết luận. Làm thí nghiệm ảo ở đây, rồi làm thí nghiệm thật ở nhà cùng người lớn.
The experiment could not load. Check your connection and try again. ⇒ Chưa tải được thí nghiệm. Kiểm tra mạng rồi thử lại.
Lesson {} · Grammar ⇒ Bài {} · Ngữ pháp
Grammar · Lesson {} ⇒ Ngữ pháp · Bài {}
The video for this lesson is being made. Read the rule and try the questions. ⇒ Video của bài này đang được làm. Bạn đọc quy tắc và làm thử các câu hỏi nhé.
Continue practice · {}/{} ⇒ Luyện tiếp · {}/{}
Review the notes ⇒ Xem lại bài đọc
You have finished the Core questions for section {}. ⇒ Bạn đã làm xong câu cơ bản của phần {}.
Section {} is now unlocked. ⇒ Phần {} đã mở.
The Unit Test opens once every section is done. ⇒ Bài kiểm tra Unit mở khi bạn làm xong mọi phần.
Practice and * Advanced questions stay open and are optional. ⇒ Câu luyện thêm và câu * Nâng cao vẫn mở, làm hay không tuỳ bạn.
Go to section {} ⇒ Đến phần {}
Worked solution ⇒ Lời giải
Video solution ⇒ Lời giải bằng video
The worked solution appears once you have finished this question. Stuck? Press “Check answer” for a step-by-step hint. ⇒ Lời giải hiện ra khi bạn làm xong câu này. Chưa làm được? Bấm “Kiểm tra đáp án” để xem gợi ý từng bước.
Lesson {}: {t} ⇒ Bài {}: {}
Re-read the key ideas and worked examples for this objective. ⇒ Đọc lại ý chính và ví dụ có lời giải của mục tiêu này.
Open the lesson ⇒ Mở bài học
Video clip: {t} ⇒ Đoạn video: {}
Lesson {} · {t} in the full video ⇒ Bài {} · {} trong video đầy đủ
Watch this clip ⇒ Xem đoạn này
Right first time: 1 mark · second try: ½ mark. Two wrong tries: the answer is explained step by step ⇒ Đúng ngay lần đầu: 1 điểm · đúng ở lần thứ hai: ½ điểm. Sai hai lần thì có lời giải từng bước
Extreme – optional and very hard: new situations, several steps and written paragraphs. Each one you finish earns a badge. ⇒ Cực khó, không bắt buộc: tình huống mới, nhiều bước và viết đoạn văn. Mỗi câu làm xong được một huy hiệu.
Practice – optional for unlocking, but it makes you stronger before the Unit Test. ⇒ Luyện thêm: không bắt buộc để mở bài, nhưng giúp bạn vững hơn trước bài kiểm tra Unit.
Unit {} › {} › {t} › question {} ⇒ Unit {} › {} › {} › câu {}
Learning objective: ⇒ Mục tiêu học tập:
question {} ⇒ câu {}
# worksheet, topic, certificate, buying
Opened by {t} on {t}. For self-marking only. ⇒ Mở bởi {} lúc {}. Chỉ dùng để tự chấm.
End of answers ⇒ Hết đáp án
Worked solutions ⇒ Lời giải
Mark points ({} needed): ⇒ Ý chấm điểm (cần {} ý):
Also accept: ⇒ Cũng được chấp nhận:
Common mistakes: ⇒ Lỗi hay gặp:
Worksheet {} is locked ⇒ Phiếu {} đang khoá
This browser blocked printing. ⇒ Trình duyệt đã chặn việc in.
Worksheet {} ⇒ Phiếu bài tập {}
Full worksheet ⇒ Cả phiếu
Mark your printed worksheet with a different coloured pen, then read the reasons for anything you got wrong. ⇒ Chấm phiếu đã in bằng bút màu khác, rồi đọc lý do ở những câu bạn làm sai.
Print / save as PDF ⇒ In hoặc lưu PDF
Hide answers ⇒ Ẩn đáp án
Get the answers? ⇒ Xem đáp án?
Answers are for checking your own work. Finish the worksheet first – looking at the answers before you try will not help you learn. ⇒ Đáp án để bạn tự chấm bài. Hãy làm xong phiếu trước; xem đáp án khi chưa thử thì không học được gì.
I have finished – show the answers ⇒ Tôi làm xong rồi, cho xem đáp án
No questions here. ⇒ Ở đây chưa có câu hỏi.
Revise topic {t} ⇒ Ôn chủ đề {}
Preview of the Cambridge {t} certificate ⇒ Xem trước chứng chỉ Cambridge {}
Certificate for {t}, code {t} ⇒ Chứng chỉ của {}, mã {}
Certificate code: ⇒ Mã chứng chỉ:
Anyone can check this certificate at ⇒ Ai cũng có thể kiểm tra chứng chỉ này tại
Downloaded. ⇒ Đã tải về.
Download cancelled. ⇒ Đã huỷ tải về.
Could not download. ⇒ Chưa tải về được.
Payments are not open yet. ⇒ Phần thanh toán chưa mở.
The payment window was closed – nothing was charged. ⇒ Cửa sổ thanh toán đã đóng, chưa trừ tiền.
Payment received – your course opens in a minute. Reload the page if it does not. ⇒ Đã nhận thanh toán, khoá học mở trong một phút. Nếu chưa mở, hãy tải lại trang.
You already have this course. ⇒ Bạn đã có khoá học này.
The payment page could not load. Check your connection and try again. ⇒ Chưa tải được trang thanh toán. Kiểm tra mạng rồi thử lại.
See details ⇒ Xem chi tiết
Unit 3 free ⇒ Miễn phí Unit 3
Could not load the courses. ⇒ Chưa tải được danh sách khoá học.
English as a Second Language ⇒ Tiếng Anh (ESL)
Hello! Pick your stage. ⇒ Xin chào! Hãy chọn Stage của bạn.
This course is being written by the Camday teaching team. It will work like Cambridge {t}: short lesson videos with pause questions, practice for every topic, print-only worksheets, timed Unit Tests in the exam room and a certificate. ⇒ Đội ngũ giáo viên Camday đang soạn khoá này. Khoá sẽ giống Cambridge {}: video bài học ngắn có câu hỏi giữa chừng, luyện tập từng chủ đề, phiếu để in, bài kiểm tra Unit có tính giờ và chứng chỉ.
Curriculum strands ⇒ Các mạch kiến thức
Checkpoint: the test at the end of Stage 9 ⇒ Checkpoint: bài thi cuối Stage 9
Thank you – we will tell you when it opens. ⇒ Cảm ơn bạn. Camday sẽ báo khi khoá mở.
Tell me when it opens ⇒ Báo tôi khi khoá mở
Lessons 1.1 and 3.1 are open: the film and its practice. A free account opens the whole of Units 1 and 3, a plan opens every unit. ⇒ Bài 1.1 và 3.1 đang mở: video và phần luyện tập. Tài khoản miễn phí mở trọn Unit 1 và 3, gói học mở mọi unit.
Units 1 and 3 are open ⇒ Unit 1 và 3 đang mở
You are enrolled in Cambridge {t}. ⇒ Bạn đã đăng ký Cambridge {}.
Cambridge {t} is a separate course. ⇒ Cambridge {} là một khoá riêng.
Enrolled in Cambridge {t} ⇒ Đã đăng ký Cambridge {}
The Cambridge {t} units open here as soon as they have been reviewed. You will get a notification. ⇒ Các unit của Cambridge {} mở ở đây ngay khi duyệt xong. Bạn sẽ nhận được thông báo.
# the island map
Music on ⇒ Bật nhạc
Brilliant, explorer! You won {} new star. {t} ⇒ Tuyệt vời! Bạn vừa có thêm {} sao.
Brilliant, explorer! You won {} new stars. {t} ⇒ Tuyệt vời! Bạn vừa có thêm {} sao.
You explored every {t}. Go and open the treasure! ⇒ Bạn đã khám phá hết. Đi mở kho báu thôi!
In this lesson ⇒ Trong bài này
Words to learn ⇒ Từ cần học
Revisit ⇒ Ghé lại
Continue exploring ⇒ Khám phá tiếp
Let's hike ⇒ Đi thôi
Let's dive ⇒ Đi thôi
Let's climb ⇒ Đi thôi
Let's sail ⇒ Đi thôi
Let's fly ⇒ Đi thôi
Let's zoom ⇒ Đi thôi
Let's start hiking! ⇒ Đi thôi
Let's dive in! ⇒ Đi thôi
Let's start climbing! ⇒ Đi thôi
Let's set sail! ⇒ Đi thôi
Let's blast off! ⇒ Đi thôi
Let's zoom away! ⇒ Đi thôi
Start Unit {} ⇒ Bắt đầu Unit {}
See the Unit Tests ⇒ Xem các bài kiểm tra Unit
Start the Unit {} expedition ⇒ Bắt đầu chặng Unit {}
Unit Tests still to pass ({} of {}): ⇒ Bài kiểm tra Unit còn phải đạt ({}/{}):
Every Unit Test is passed! ⇒ Đã đạt mọi bài kiểm tra Unit!
Earned! ⇒ Đã nhận!
Stage {} badges ⇒ Huy hiệu Stage {}
One badge for each subject of Stage {}. Pass every Unit Test of a subject to win its badge. ⇒ Mỗi môn của Stage {} có một huy hiệu. Đạt mọi bài kiểm tra Unit của môn nào thì nhận huy hiệu môn đó.
Treasure found · {t} ⇒ Đã tìm thấy kho báu · {}
My certificate ⇒ Chứng chỉ của tôi
My treasures ⇒ Kho báu của tôi
Every {t} you explore adds the rule you discovered. Read them before a Unit Test! ⇒ Mỗi nơi bạn khám phá thêm một quy tắc vào đây. Đọc lại trước bài kiểm tra Unit nhé!
Win all 3 stars and write your rule here. ⇒ Đạt đủ 3 sao rồi viết quy tắc của bạn vào đây.
Explore this {t} to find the rule. ⇒ Khám phá nơi này để tìm ra quy tắc.
Explorer's notebook · {} of {} rules ⇒ Sổ tay thám hiểm · {}/{} quy tắc
Win all 3 stars on {t} to bring its specimen home. ⇒ Đạt đủ 3 sao ở {} để mang mẫu vật về.
Specimen cabinet · {} of {} ⇒ Tủ mẫu vật · {}/{}
Five-minute experiments with things at home. Tick the ones you have tried. ⇒ Thí nghiệm năm phút với đồ có ở nhà. Đánh dấu những thí nghiệm bạn đã làm.
Home scientist! Great experimenting. ⇒ Nhà khoa học tại nhà! Làm thí nghiệm giỏi lắm.
Voice off ⇒ Tắt tiếng đọc
The story of ⇒ Câu chuyện về
Next › ⇒ Tiếp ›
You went through every group and finished the Unit {} expedition. {t} treasure is yours! ⇒ Bạn đã đi hết chặng Unit {}. Kho báu thuộc về bạn!
The treasure is waiting at the end of the journey. Pass every Unit Test (all {} expeditions) to open the chest and earn your certificate. ⇒ Kho báu đang đợi ở cuối hành trình. Đạt mọi bài kiểm tra Unit (đủ {} chặng) để mở rương và nhận chứng chỉ.
Unit {} expedition ⇒ Chặng Unit {}
Done – {}% ⇒ Đã xong: {}%
{t}'s treasure ⇒ Kho báu của {}
Cambridge {t} units ⇒ Các unit của Cambridge {}
Island library ⇒ Thư viện của đảo
Your mission waits here while you look. ⇒ Nhiệm vụ vẫn đợi bạn ở đây.
Lesson document ⇒ Tài liệu bài học
Try it at home ⇒ Thử làm ở nhà
We did it! ⇒ Làm được rồi!
# plans and paying
Create a free account first ⇒ Hãy tạo tài khoản miễn phí trước
Open Units 1 and 3 free ⇒ Mở Unit 1 và 3 miễn phí
You are enrolled in Stage {}. ⇒ Bạn đã đăng ký Stage {}.
Pay {t} ⇒ Thanh toán {}
No money is taken on the test server. ⇒ Đây là máy chủ thử: không trừ tiền.
Units 1 and 3 open at once, with everything in them. You can pay later. ⇒ Unit 1 và 3 mở ngay, đủ mọi phần. Bạn thanh toán sau cũng được.
Everything in the course for **6 months** ⇒ Mọi thứ trong khoá học, trong **6 tháng**
Everything in the course for **12 months** ⇒ Mọi thứ trong khoá học, trong **12 tháng**
Online payment opens soon. To enrol now, write to ⇒ Thanh toán trực tuyến sắp mở. Muốn đăng ký ngay, hãy viết cho
Cambridge {t} course ⇒ Khoá học Cambridge {}
Best value · save {}% ⇒ Tiết kiệm nhất · giảm {}%
Units 1 and 3 of your stage, in all three subjects ⇒ Unit 1 và Unit 3 trong Stage của con, ở cả ba môn
All {} subjects ⇒ Cả {} môn
Try Units 1 and 3 free first, or pay now. ⇒ Học thử miễn phí Unit 1 và 3, hoặc thanh toán ngay.
Welcome to Camday! You are enrolled in {t}. ⇒ Chào mừng đến với Camday! Bạn đã đăng ký {}.
Account created – your guest progress is saved! ⇒ Đã tạo tài khoản, tiến độ học thử được giữ lại!
Account created! ⇒ Đã tạo tài khoản!
Units 1 and 3 are open, with everything in them. ⇒ Unit 1 và 3 đang mở, đủ mọi phần.
# question bank, tester tools
Log in to see the Question Bank ⇒ Đăng nhập để xem Ngân hàng câu hỏi
The Question Bank opens with an account and a plan for the course. ⇒ Ngân hàng câu hỏi mở khi có tài khoản và gói học của khoá này.
Any difficulty ⇒ Mọi mức độ
Any type ⇒ Mọi dạng
Multiple choice ⇒ Trắc nghiệm
Diagrams & data ⇒ Hình và số liệu
Other (match, order…) ⇒ Dạng khác (ghép, sắp xếp…)
Right first try ⇒ Đúng ngay lần đầu
Right 1st try ⇒ Đúng lần đầu
All objectives ⇒ Mọi mục tiêu
Bookmark ⇒ Đánh dấu
Required for the lesson ⇒ Bắt buộc của bài học
Question Bank · {} chosen question ⇒ Ngân hàng câu hỏi · {} câu đã chọn
Question Bank · {} chosen questions ⇒ Ngân hàng câu hỏi · {} câu đã chọn
Remove the {t} filter ⇒ Bỏ bộ lọc {}
Search: “{t}” ⇒ Tìm: “{}”
Clear all ⇒ Xoá hết
No questions match these filters ⇒ Không có câu nào khớp với bộ lọc
Remove a filter or clear them all to see more. ⇒ Bỏ bớt bộ lọc hoặc xoá hết để xem thêm.
Clear all filters ⇒ Xoá hết bộ lọc
Done – ⇒ Xong:
PREVIEW ONLY ⇒ CHỈ CÓ Ở BẢN XEM THỬ
Tester tools ⇒ Công cụ thử nghiệm
Jump ahead to try every feature without answering all {} questions. Simulated items count as done with full marks and are flagged “sim” in the data. ⇒ Đi nhanh để thử mọi chức năng mà không phải làm hết {} câu. Câu giả lập được tính là làm đúng và có dấu “sim” trong dữ liệu.
Complete {} ⇒ Làm xong {}
Complete all sections → Unit Test ⇒ Làm xong mọi phần → Bài kiểm tra Unit
Complete all sections ⇒ Làm xong mọi phần
Done – the other {} units are marked as passed at 82%. ⇒ Xong: {} unit còn lại được tính là đạt 82%.
Pass the other {} units (82%) ⇒ Đạt {} unit còn lại (82%)
Done – every lesson of this stage is marked as finished. ⇒ Xong: mọi bài của Stage này được tính là đã học.
Finish every lesson ⇒ Học xong mọi bài
Done – an end-of-year exam is marked as passed at 80%. ⇒ Xong: một đề cuối năm được tính là đạt 80%.
Pass an end-of-year exam (80%) ⇒ Đạt một đề cuối năm (80%)
Done – +4 800 XP (level 10). ⇒ Xong: +4.800 XP (cấp 10).
Add XP to reach level 10 ⇒ Thêm XP lên cấp 10
This account is now an administrator – open Staff from the account menu. ⇒ Tài khoản này đã là quản trị viên. Mở trang nhân viên từ menu tài khoản.
Make this account staff ⇒ Đặt tài khoản này là nhân viên
Reset Unit {}? ⇒ Đặt lại Unit {}?
This clears all Unit {} progress, tests, certificate and ranking score for this learner. ⇒ Việc này xoá mọi tiến độ, bài kiểm tra, chứng chỉ và điểm xếp hạng của Unit {}.
"""
ROWS = []
def add(text):
    for l in text.strip().split('\n'):
        if not l.strip() or l.startswith('#'): continue
        en, vi = l.split(' ⇒ ') if ' ⇒ ' in l else (l.rstrip(' ⇒'), ''); ROWS.append((en.strip(), vi.strip()))
add(TEXT)
add("""
# exam room
The clock kept running. This has been recorded with your paper. If you leave once more, your paper is handed in automatically. ⇒ Đồng hồ vẫn chạy. Việc rời phòng thi đã được ghi lại cùng bài làm. Nếu rời thêm một lần nữa, bài sẽ tự nộp.
The clock kept running. This has been recorded with your paper. If you leave {t}, your paper is handed in automatically. ⇒ Đồng hồ vẫn chạy. Việc rời phòng thi đã được ghi lại cùng bài làm. Nếu rời thêm vài lần nữa, bài sẽ tự nộp.
Return to the exam ⇒ Quay lại bài thi
Paper handed in ⇒ Đã nộp bài
You left the exam room {} times, so your paper has been handed in automatically. ⇒ Bạn đã rời phòng thi {} lần nên bài được tự động nộp.
Left the exam room {} time. ⇒ Đã rời phòng thi {} lần.
Left the exam room {} times. ⇒ Đã rời phòng thi {} lần.
Left the exam room {} times – the paper was handed in automatically. ⇒ Đã rời phòng thi {} lần, bài được tự động nộp.
Could not submit ⇒ Chưa nộp được
Submit your paper? ⇒ Nộp bài?
Submit ⇒ Nộp bài
You still have {} flagged question, with {t} left. Submit now? ⇒ Còn {} câu đã đánh dấu và còn {}. Nộp bài luôn?
You still have {} flagged questions, with {t} left. Submit now? ⇒ Còn {} câu đã đánh dấu và còn {}. Nộp bài luôn?
You still have {} flagged question and {} unanswered, with {t} left. Submit now? ⇒ Còn {} câu đã đánh dấu, {} câu chưa trả lời và còn {}. Nộp bài luôn?
You still have {} flagged questions and {} unanswered, with {t} left. Submit now? ⇒ Còn {} câu đã đánh dấu, {} câu chưa trả lời và còn {}. Nộp bài luôn?
You have {} unanswered question(s) and {t} left. Submit now? ⇒ Còn {} câu chưa trả lời và còn {}. Nộp bài luôn?
After you submit you will see your score and the solutions. ⇒ Nộp xong bạn sẽ thấy điểm và lời giải.
This paper is already running – carry on where you stopped. The clock has not stopped. ⇒ Đề này đang làm dở. Bạn làm tiếp từ chỗ đã dừng; đồng hồ vẫn chạy.
The Unit Test opens when you have {t} and finished all {} {t} questions in this unit. ⇒ Bài kiểm tra Unit mở khi bạn học xong mọi bài và làm xong {1} câu cần làm của unit này.
Every Unit Test is timed ({} minutes, pass above 70%). ⇒ Mọi bài kiểm tra Unit đều tính giờ ({} phút, đạt trên 70%).
They open with a plan. ⇒ Các bài này mở khi có gói học.
Those of Units 1 and 3 are open, the others open with a plan. ⇒ Bài của Unit 1 và 3 đang mở, các bài khác mở khi có gói học.
Review first · {} question ⇒ Ôn lại trước · {} câu
Review first · {} questions ⇒ Ôn lại trước · {} câu
We could not load your papers. Check the internet, then open this page again. ⇒ Chưa tải được các đề. Kiểm tra mạng rồi mở lại trang này.
Pass all {} tests for your {t} certificate – you have {}. ⇒ Đạt đủ {} bài kiểm tra để nhận chứng chỉ {}. Bạn đã đạt {}.
Cambridge Primary Checkpoint ⇒ Cambridge Primary Checkpoint
Cambridge Lower Secondary Checkpoint ⇒ Cambridge Lower Secondary Checkpoint
Checkpoint papers ⇒ Đề Checkpoint
Five sets for Science Stage {} in the format of the Checkpoint test. Marked the moment you hand in. ⇒ Năm bộ đề Khoa học Stage {} theo đúng dạng bài thi Checkpoint. Nộp bài là có điểm ngay.
Five sets for Mathematics Stage {} in the format of the Checkpoint test. Marked the moment you hand in. ⇒ Năm bộ đề Toán Stage {} theo đúng dạng bài thi Checkpoint. Nộp bài là có điểm ngay.
Five sets for English as a Second Language Stage {} in the format of the Checkpoint test. Marked the moment you hand in. ⇒ Năm bộ đề Tiếng Anh Stage {} theo đúng dạng bài thi Checkpoint. Nộp bài là có điểm ngay.
Open Checkpoint ⇒ Mở Checkpoint
Number ⇒ Số
Algebra ⇒ Đại số
Geometry and measure ⇒ Hình học và đo lường
Statistics and probability ⇒ Thống kê và xác suất
Biology ⇒ Sinh học
Chemistry ⇒ Hoá học
Physics ⇒ Vật lý
Thinking and working scientifically ⇒ Tư duy và làm việc khoa học
Test and admin accounts are not counted in the average or the list. Your rank shows where your best would come. ⇒ Tài khoản thử và quản trị không tính vào điểm trung bình và bảng xếp hạng. Thứ hạng của bạn cho biết điểm cao nhất của bạn đứng ở đâu.
No learners on the leaderboard yet. Be the first! ⇒ Bảng xếp hạng chưa có ai. Hãy là người đầu tiên!
Each learner counts once, with their best score; equal scores are split by the quicker time. ⇒ Mỗi học sinh tính một lần với điểm cao nhất; bằng điểm thì ai làm nhanh hơn đứng trên.
Your nickname is shown to others. ⇒ Biệt danh của bạn hiện cho người khác thấy.
Others see you as “Camday learner”. ⇒ Người khác thấy bạn là “Camday learner”.
Change this in Settings ⇒ Đổi trong Cài đặt
Checkpoint · {t} Stage {} ⇒ Checkpoint · {} Stage {}
Sign up free to ⇒ Đăng ký miễn phí để
The answer as a drawing ⇒ Đáp án bằng hình vẽ
Read it to me ⇒ Đọc cho tôi nghe
Periodic Table, elements 1 to 118 ⇒ Bảng tuần hoàn, nguyên tố 1 đến 118
fraction / decimal ⇒ phân số / số thập phân
degrees ⇒ độ
Make the calculator small ⇒ Thu nhỏ máy tính
Close the calculator ⇒ Đóng máy tính
This paper is not open for you ⇒ Đề này chưa mở cho bạn
This paper is part of the course for this stage. ⇒ Đề này thuộc khoá học của Stage này.
Written paragraph: checked against the mark scheme, a teacher marks it if needed. ⇒ Đoạn văn: đối chiếu với thang điểm, giáo viên chấm khi cần.
Marked by a Camday marker. ⇒ Giáo viên Camday chấm câu này.
“{t}” saved to My words ⇒ Đã lưu “{}” vào Từ của tôi
The mark scheme is not open yet ⇒ Thang điểm chưa mở
The mark scheme opens after you have sat this paper once. Sit it first, then download the mark scheme. ⇒ Thang điểm mở sau khi bạn làm đề này một lần. Làm đề trước, rồi tải thang điểm.
This paper is part of your course plan. ⇒ Đề này nằm trong gói học.
This is a listening paper ⇒ Đây là đề nghe
Do it here on Camday with the sound on. It has no printed copy. ⇒ Làm ngay trên Camday, nhớ bật loa. Đề này không có bản in.
One mark for each point: ⇒ Mỗi ý một điểm:
The paper ⇒ Đề
Download answer key (PDF) ⇒ Tải đáp án (PDF)
Download mark scheme (PDF) ⇒ Tải thang điểm (PDF)
Download paper (PDF) ⇒ Tải đề (PDF)
Choose "Save as PDF" in the print window. ⇒ Trong cửa sổ in, chọn "Lưu dưới dạng PDF".
This writing is not about the task, so it gets no marks. Read the task again: what must you write about? ⇒ Bài viết không đúng yêu cầu nên không có điểm. Đọc lại đề: bạn phải viết về điều gì?
One mark for each point ⇒ Mỗi ý một điểm
A model answer ⇒ Bài mẫu
Listen again and read the words. ⇒ Nghe lại và đọc lời thoại.
Word games for section {} are locked ⇒ Trò chơi từ vựng của phần {} đang khoá
Certificate of participation ⇒ Chứng nhận tham gia
Questions 1–4 are worth 5 marks and 5–12 are worth 10 marks. ⇒ Câu 1–4 mỗi câu 5 điểm, câu 5–12 mỗi câu 10 điểm.
Questions 1–15 are worth 5 marks and 16–25 are worth 6 marks. ⇒ Câu 1–15 mỗi câu 5 điểm, câu 16–25 mỗi câu 6 điểm.
Timed paper running ⇒ Đang làm đề tính giờ
Results & solutions ⇒ Kết quả và lời giải
Practise again ⇒ Luyện lại
Carry on practising ⇒ Luyện tiếp
Back to the paper ⇒ Quay lại đề
Sign up free to sit Maths Challenge papers ⇒ Đăng ký miễn phí để làm đề Maths Challenge
You have practised this paper ⇒ Bạn đã luyện đề này
You have already seen solutions to some of its questions, so it can no longer be sat as a timed paper. Choose another paper for an award. ⇒ Bạn đã xem lời giải của vài câu nên không làm đề này dạng tính giờ được nữa. Chọn đề khác để nhận giải.
One timed attempt per paper. Afterwards you can review every question with its worked solution. ⇒ Mỗi đề làm tính giờ một lần. Sau đó bạn xem lại từng câu kèm lời giải.
Being marked ⇒ Đang chấm
Your paper is being marked. Check back in a moment. ⇒ Bài của bạn đang được chấm. Lát nữa quay lại xem nhé.
Time taken: {} min {} s of {} min (after the time limit) ⇒ Thời gian làm bài: {} phút {} giây trên {} phút (quá giờ)
Time taken: {} min {} s ⇒ Thời gian làm bài: {} phút {} giây
Time taken: {} min {} s (after the time limit) ⇒ Thời gian làm bài: {} phút {} giây (quá giờ)
Sign up to practise Maths Challenge papers ⇒ Đăng ký để luyện đề Maths Challenge
Practice question by question opens with a plan ⇒ Phần luyện từng câu mở khi có gói học
Paper {} · practice ⇒ Đề {} · luyện tập
Warm-up ⇒ Khởi động
Right! ⇒ Đúng!
Answer the question first. ⇒ Hãy trả lời câu hỏi trước.
Could not check ⇒ Chưa kiểm tra được
You have sat this paper; practice here does not change your award. ⇒ Bạn đã làm đề này; luyện ở đây không đổi giải của bạn.
Your first answer to each question is the one that counts. Rough paper helps! ⇒ Câu trả lời đầu tiên của mỗi câu là câu được tính. Nên có giấy nháp!
A written answer is waiting for a Camday marker. ⇒ Có câu tự luận đang đợi giáo viên Camday chấm.
You have passed every Unit Test too – collect your certificate! ⇒ Bạn cũng đã đạt mọi bài kiểm tra Unit. Hãy nhận chứng chỉ!
Pass every Unit Test as well to earn your Cambridge {t} certificate. ⇒ Đạt thêm mọi bài kiểm tra Unit để nhận chứng chỉ Cambridge {}.
Revise the units below and try another paper. ⇒ Ôn lại các unit dưới đây rồi thử đề khác.
Revise Unit {} ⇒ Ôn Unit {}
Solutions – Paper {} ⇒ Lời giải · Đề {}
Mark: ⇒ Điểm:
You finished every expedition and found the treasure. ⇒ Bạn đã đi hết các chặng và tìm thấy kho báu.
You finished every expedition! Your guide is waiting at the treasure… ⇒ Bạn đã đi hết các chặng! Người dẫn đường đang đợi bạn ở kho báu…
Finish the journey ⇒ Kết thúc hành trình
On my own = right first time with no hint · After help = right after a hint or a second try · Practise again = not right yet. ⇒ Tự làm = đúng ngay lần đầu, không cần gợi ý · Sau khi được giúp = đúng sau gợi ý hoặc ở lần thử thứ hai · Luyện lại = chưa đúng.
Rewatch lesson {}: {t} ⇒ Xem lại bài {}: {}
# concept map, words, leaderboard, settings, help
Concept map coming soon. ⇒ Sơ đồ khái niệm sắp có.
Words you found tricky in Unit {} ⇒ Những từ bạn thấy khó ở Unit {}
Save them so you can practise them again. ⇒ Lưu lại để luyện thêm.
No words here yet. ⇒ Chưa có từ nào ở đây.
Your word book is empty. Tap ☆ Save on a word in a lesson, or add your own word below. ⇒ Sổ từ đang trống. Chạm ☆ Lưu ở một từ trong bài, hoặc tự thêm từ bên dưới.
My own words ⇒ Từ tôi tự thêm
My note… ⇒ Ghi chú của tôi…
My note for ⇒ Ghi chú cho
Lesson {} with check questions ⇒ Bài {} kèm câu hỏi
All questions for {} ⇒ Mọi câu hỏi của bài {}
Full lesson {} with pause questions ⇒ Cả bài {} kèm câu hỏi giữa chừng
Questions for this topic open after: ⇒ Câu hỏi của chủ đề này mở sau khi học:
Try {} question on this idea ⇒ Làm thử {} câu về ý này
Try {} questions on this idea ⇒ Làm thử {} câu về ý này
Your progress ⇒ Tiến độ của bạn
Sign up free to keep your progress on any device. ⇒ Đăng ký miễn phí để giữ tiến độ trên mọi thiết bị.
You have earned this certificate ⇒ Bạn đã nhận chứng chỉ này
Open my certificate ⇒ Mở chứng chỉ của tôi
Sound effects are off – switch them on in Settings ⇒ Hiệu ứng âm thanh đang tắt. Bật trong Cài đặt
Treasure, stage badge and certificate earned ⇒ Đã nhận kho báu, huy hiệu Stage và chứng chỉ
Complete ⇒ Hoàn thành
Not passed yet ⇒ Chưa đạt
Only you can see this ⇒ Chỉ mình bạn thấy
Ranking score = (Σ first-pass % of each unit) ÷ number of units ⇒ Điểm xếp hạng = tổng % lần đạt đầu tiên của các unit ÷ số unit
You are hidden. ⇒ Tên bạn đang ẩn.
Only you can see your own row. You can show your nickname in ⇒ Chỉ mình bạn thấy dòng của mình. Bạn có thể hiện biệt danh trong
Only nicknames are shown, and only for learners who have switched the leaderboard on. ⇒ Chỉ hiện biệt danh, và chỉ của những học sinh đã bật bảng xếp hạng.
You have practised this paper, so it can no longer be sat as a timed paper. ⇒ Bạn đã luyện đề này nên không làm dạng tính giờ được nữa.
Sit this paper first to see all its solutions. ⇒ Làm đề này trước để xem toàn bộ lời giải.
That question is not on this paper. ⇒ Câu đó không có trong đề này.
This course is not open yet. ⇒ Khoá học này chưa mở.
Only administrators can do this. ⇒ Chỉ quản trị viên làm được việc này.
Please tick the parental consent box. ⇒ Hãy tích ô cha mẹ đồng ý.
Type the confirmation exactly as shown. ⇒ Gõ đúng dòng xác nhận như trên màn hình.
Staff only. ⇒ Chỉ dành cho nhân viên.
United Kingdom ⇒ Vương quốc Anh
Another country ⇒ Nước khác
This course is coming soon. ⇒ Khoá học này sắp ra mắt.
Show me on the leaderboard? ⇒ Hiện tên tôi trên bảng xếp hạng?
Your nickname and ranking score will be visible to other Camday learners. Nothing else is shown. You can switch this off at any time. ⇒ Học sinh Camday khác sẽ thấy biệt danh và điểm xếp hạng của bạn. Không hiện gì thêm. Bạn tắt lúc nào cũng được.
Keep me hidden ⇒ Vẫn ẩn tên tôi
Show my nickname ⇒ Hiện biệt danh
Shown in the app and, if you switch it on, on the leaderboard. ⇒ Hiện trong ứng dụng, và trên bảng xếp hạng nếu bạn bật.
Camday is installed on this device. ⇒ Camday đã được cài trên máy này.
Reminders could not be turned on here. ⇒ Chưa bật được lời nhắc trên máy này.
On iPhone and iPad, add Camday to the home screen first. ⇒ Trên iPhone và iPad, hãy thêm Camday vào màn hình chính trước.
Delete your account? ⇒ Xoá tài khoản?
This deletes your account, all progress, tests and certificates. This cannot be undone. ⇒ Việc này xoá tài khoản, mọi tiến độ, bài kiểm tra và chứng chỉ. Không khôi phục được.
Type DELETE MY ACCOUNT to confirm ⇒ Gõ DELETE MY ACCOUNT để xác nhận
Delete everything ⇒ Xoá tất cả
Free while we test ⇒ Miễn phí trong giai đoạn thử nghiệm
Go to learning ⇒ Vào học
Send feedback ⇒ Gửi góp ý
Change of plan or refund ⇒ Đổi gói hoặc hoàn tiền
Personal data ⇒ Dữ liệu cá nhân
Complaint, or a mark to be checked again ⇒ Khiếu nại, hoặc xin chấm lại
Thanks – we have your message and will reply by email. ⇒ Cảm ơn bạn. Camday đã nhận tin và sẽ trả lời qua email.
The marked answer looks wrong ⇒ Đáp án có vẻ sai
The question is unclear ⇒ Câu hỏi khó hiểu
Spelling or typing mistake ⇒ Lỗi chính tả hoặc đánh máy
Problem with the video ⇒ Lỗi video bài học
What did you notice? ⇒ Bạn thấy điều gì?
Question {t}. Our teaching team reads every report. ⇒ Câu {}. Giáo viên của Camday đọc mọi báo lỗi.
What kind of problem? ⇒ Lỗi thuộc loại nào?
Send report ⇒ Gửi báo lỗi
Thanks – report sent ⇒ Cảm ơn bạn, đã gửi báo lỗi
Genuine: {t} completed the Camday course for Cambridge {t} on {t}. ⇒ Chứng chỉ thật: {} đã hoàn thành khoá Cambridge {} của Camday ngày {}.
No certificate has this code. ⇒ Không có chứng chỉ nào mang mã này.
Sign up free to join the leaderboard ⇒ Đăng ký miễn phí để vào bảng xếp hạng
Sign up free to get your own account ⇒ Đăng ký miễn phí để có tài khoản riêng
Remember to finish the {} experiment ⇒ Nhớ làm xong thí nghiệm {}
Sign up free to continue ⇒ Đăng ký miễn phí để học tiếp
Something went wrong loading this page. ⇒ Trang này chưa tải được.
A parent confirms ⇒ Cha mẹ xác nhận
My own choices ⇒ Lựa chọn của tôi
Tutor Camday is part of the 1-year plan. ⇒ Tutor Camday có trong gói 1 năm.
Tutor Camday is closed while a test is open. Good luck! ⇒ Tutor Camday đóng khi bạn đang làm bài kiểm tra. Chúc bạn làm tốt!
You have used today’s questions. Come back tomorrow, or ask your teacher. ⇒ Bạn đã hỏi hết số câu của hôm nay. Mai quay lại nhé, hoặc hỏi giáo viên.
Tutor Camday is for learners on this course. ⇒ Tutor Camday dành cho học sinh của khoá này.
Tutor Camday is not switched on yet. ⇒ Tutor Camday chưa được bật.
Ask about this lesson… ⇒ Hỏi về bài này…
Tutor Camday cannot answer right now. Please try again in a minute. ⇒ Tutor Camday chưa trả lời được lúc này. Lát nữa thử lại nhé.
New chat ⇒ Cuộc trò chuyện mới
The tutor gives hints first, so you learn to solve it yourself. Do not share your full name, address or school. ⇒ Gia sư gợi ý trước để bạn tự giải được. Đừng ghi họ tên đầy đủ, địa chỉ hay tên trường.
Ask Tutor ⇒ Hỏi Tutor
Hi! Stuck on “{t}”? Tell me the question and what you have tried. ⇒ Chào bạn! Đang vướng ở “{}” à? Cho mình biết câu hỏi và bạn đã thử gì.
Hi! Tell me what you are stuck on and what you have tried. ⇒ Chào bạn! Cho mình biết bạn đang vướng ở đâu và đã thử gì.
# the question itself
Zoom in on the scale ⇒ Phóng to vạch chia
Position ⇒ Vị trí
Label for position ⇒ Nhãn cho vị trí
Tap an item on the left, then its match here ⇒ Chạm một mục bên trái, rồi chạm mục khớp với nó ở đây
Working, line {} ⇒ Cách làm, dòng {}
This step is right ⇒ Bước này đúng
Type straight into the box: / makes a fraction, ^ makes a power, the arrow keys move between the boxes. Letters next to each other multiply (3xy). ⇒ Gõ thẳng vào ô: / tạo phân số, ^ tạo số mũ, phím mũi tên để chuyển ô. Các chữ viết liền nhau là phép nhân (3xy).
Gap ⇒ Chỗ trống
Write your answer in English (full sentences, use because / so). ⇒ Viết câu trả lời bằng tiếng Anh (câu đầy đủ, dùng because / so).
Write in English ⇒ Viết bằng tiếng Anh
Writing frame: ⇒ Khung gợi ý viết:
Show a writing frame ⇒ Hiện khung gợi ý viết
Hide the writing frame ⇒ Ẩn khung gợi ý viết
Add point ⇒ Thêm điểm
Or type: x = ⇒ Hoặc gõ: x =
Eyepiece ×{} · Objective ×{} → Total magnification ×{} ⇒ Thị kính ×{} · Vật kính ×{} → Độ phóng đại ×{}
More cells across the field of view ⇒ Thấy nhiều tế bào hơn trong thị trường
Fewer cells across the field of view ⇒ Thấy ít tế bào hơn trong thị trường
The same number of cells ⇒ Số tế bào không đổi
Number of cells ⇒ Số tế bào
Record result ⇒ Ghi kết quả
Predict: ⇒ Dự đoán:
If you change from a low-power to a high-power objective lens, what will you see? ⇒ Nếu đổi từ vật kính nhỏ sang vật kính lớn, bạn sẽ thấy gì?
Change ONE variable: ⇒ Thay đổi MỘT yếu tố:
Observe & record: ⇒ Quan sát và ghi lại:
Conclude: ⇒ Kết luận:
Compare at least 2 trials. ⇒ So sánh ít nhất 2 lần thử.
You have no wrong typed answers left in this unit – great! Think of a mistake you often make instead. ⇒ Bạn không còn câu tự gõ nào sai trong unit này, giỏi lắm! Thay vào đó, hãy nghĩ về một lỗi bạn hay mắc.
Earlier you wrote: ⇒ Trước đó bạn viết:
Fix it first: ⇒ Sửa câu này trước:
Source: ⇒ Nguồn:
Read the text again ⇒ Đọc lại bài
Not all correct yet ({t}) ⇒ Chưa đúng hết ({})
Listen · 🎤 Repeat ⇒ Nghe và đọc lại
Finished: you understood {} of {} parts ⇒ Xong: bạn hiểu {}/{} phần
You recorded yourself in {} of {} parts. ⇒ Bạn đã ghi âm {}/{} phần.
I said it ⇒ Tôi đã đọc
I said it aloud ⇒ Tôi đã đọc to
Record again ⇒ Ghi âm lại
No microphone allowed – that is fine: say the words aloud, then tap “I said it aloud”. ⇒ Micro chưa được phép, không sao cả: bạn đọc to rồi chạm “Tôi đã đọc to”.
Record yourself ⇒ Ghi âm giọng bạn
No microphone on this device – say the words aloud, then tap “I said it aloud”. ⇒ Máy này không có micro. Bạn đọc to rồi chạm “Tôi đã đọc to”.
Listen first. ⇒ Nghe trước đã.
The answer: ⇒ Đáp án:
Not quite – one more try. ⇒ Chưa đúng, thử lại một lần nữa nhé.
Listen again and look at the words. ⇒ Nghe lại và nhìn lời thoại.
You chose the right reason: ⇒ Bạn chọn đúng lý do:
The reason you chose was not right: ⇒ Lý do bạn chọn chưa đúng:
Mark scheme (1 mark per point): ⇒ Thang điểm (mỗi ý 1 điểm):
Photos are switched off. A parent can allow them in Settings. ⇒ Gửi ảnh đang tắt. Cha mẹ có thể cho phép trong Cài đặt.
Your working ⇒ Cách làm của bạn
# words and first experiments
Tap and say the word ⇒ Chạm và đọc từ
Tap, then say the word ⇒ Chạm rồi đọc từ
Your browser listens to check your word. Camday does not record or keep your voice. ⇒ Trình duyệt nghe để kiểm tra từ bạn đọc. Camday không ghi âm và không lưu giọng của bạn.
Perfect! You said it clearly. ⇒ Tuyệt vời! Bạn đọc rất rõ.
Well done – you said it! ⇒ Giỏi lắm, bạn đọc được rồi!
I heard “{t}”. Let's listen together. ⇒ Mình nghe thành “{}”. Cùng nghe lại nhé.
Let's listen together. ⇒ Cùng nghe lại nhé.
Listen slowly to “{t}”, then tap the microphone and say it again. ⇒ Nghe chậm “{}”, rồi chạm micro và đọc lại.
I heard “{t}”. ⇒ Mình nghe thành “{}”.
Listen again, then say “{t}”. ⇒ Nghe lại rồi đọc “{}”.
Type the word you hear ⇒ Gõ từ bạn nghe được
Listen to the word, then type it. ⇒ Nghe từ rồi gõ lại.
You said this word. ⇒ Bạn đã đọc được từ này.
You listened to this word with the teacher. Try saying it again any time. ⇒ Bạn đã nghe từ này cùng cô giáo. Lúc nào cũng có thể đọc lại.
Listening… say the word ⇒ Đang nghe… bạn đọc từ đi
I didn't hear anything. Tap the microphone and say the word clearly. ⇒ Mình chưa nghe thấy gì. Chạm micro và đọc từ thật rõ nhé.
I didn't catch that. Tap the microphone and try again. ⇒ Mình chưa nghe rõ. Chạm micro và thử lại nhé.
Speech checking could not start. ⇒ Chưa bật được phần kiểm tra phát âm.
Words for {} ⇒ Từ vựng bài {}
Tap a card to hear the word. Tap ☆ Save to keep a word in My word book. ⇒ Chạm thẻ để nghe từ. Chạm ☆ Lưu để giữ từ trong Sổ từ của tôi.
Choose an activity ⇒ Chọn một hoạt động
Beats in {} s ⇒ Số nhịp trong {} giây
Pulse rate (beats per minute) ⇒ Nhịp tim (nhịp mỗi phút)
Bar chart of your results ⇒ Biểu đồ cột kết quả của bạn
Beat! ⇒ Nhịp!
Press start, then tap “Beat!” every time the heart beats. ⇒ Bấm bắt đầu, rồi chạm “Nhịp!” mỗi lần tim đập.
Beats per minute ⇒ Nhịp mỗi phút
Not quite: you counted {} beats in {} seconds. A minute is 4 × 15 seconds, so multiply {} by 4. ⇒ Chưa đúng: bạn đếm {} nhịp trong {} giây. Một phút là 4 × 15 giây, nên lấy {} nhân 4.
Recorded: {t} – {} beats per minute. ⇒ Đã ghi: {}, {} nhịp mỗi phút.
You counted {} beats in {} seconds – good counting! ⇒ Bạn đếm {} nhịp trong {} giây. Đếm giỏi lắm!
You counted {} beats in {} seconds. (The heart really beat about {} times. Counting carefully matters – you can try again.) ⇒ Bạn đếm {} nhịp trong {} giây. (Tim thật ra đập khoảng {} nhịp. Đếm cẩn thận rất quan trọng, bạn có thể thử lại.)
How many beats in one minute? ⇒ Một phút có bao nhiêu nhịp?
Multiply by 4. ⇒ Nhân với 4.
Pull the rubber sheet down ⇒ Kéo tấm cao su xuống
Pull the rubber sheet: ⇒ Kéo tấm cao su:
The bottle is the chest, the balloon is a lung, the straw is the windpipe and the rubber sheet is the diaphragm. ⇒ Cái chai là lồng ngực, quả bóng là lá phổi, ống hút là khí quản và tấm cao su là cơ hoành.
Good reading! Now answer the questions. ⇒ Đọc số đo đúng rồi! Giờ trả lời câu hỏi nhé.
Read each height from the ruler (to the nearest {} cm). ⇒ Đọc từng chiều cao trên thước (làm tròn đến {} cm).
How I washed ⇒ Cách rửa tay
Glitter pieces left ⇒ Số hạt kim tuyến còn lại
Glitter left ⇒ Kim tuyến còn lại
Read the counter again carefully. ⇒ Đọc lại bộ đếm cẩn thận nhé.
Recorded: {t} – {} pieces left. ⇒ Đã ghi: {}, còn {} hạt.
The magnifier counted ⇒ Kính lúp đếm được
Type the number: ⇒ Gõ số:
Change one thing: ⇒ Thay đổi một thứ:
Choose a test ⇒ Chọn một phép thử
Not quite. Look at the top of the coloured bar. Which line is it next to? ⇒ Chưa đúng. Nhìn đỉnh của thanh màu. Nó ở cạnh vạch nào?
Put in ⇒ Xếp vào
All sorted correctly! ⇒ Xếp đúng hết rồi!
Tap a card, then tap its group. {} left. ⇒ Chạm một thẻ, rồi chạm nhóm của nó. Còn {} thẻ.
Now tap the group it belongs in. ⇒ Giờ chạm nhóm của thẻ này.
Think again. ⇒ Nghĩ lại nhé.
Experiment complete – well done, scientist! ⇒ Xong thí nghiệm. Giỏi lắm, nhà khoa học!
Virtual lab complete. ⇒ Đã xong thí nghiệm ảo.
Now try the experiment at home. ⇒ Giờ thử làm thí nghiệm ở nhà nhé.
What did you find out? ⇒ Bạn đã tìm ra điều gì?
You will need ⇒ Bạn cần có
Stay safe ⇒ Giữ an toàn
What to do ⇒ Cách làm
Record your results ⇒ Ghi kết quả
Results recorded. Now answer the questions about your experiment. ⇒ Đã ghi kết quả. Giờ trả lời các câu hỏi về thí nghiệm.
Home experiment complete! ⇒ Đã xong thí nghiệm ở nhà!
“{t}” removed ⇒ Đã xoá “{}”
Picture ⇒ Hình
Write a word first. ⇒ Hãy viết một từ trước.
You got {} out of {}! ⇒ Bạn đúng {}/{}!
Amazing! You know all these words. ⇒ Tuyệt vời! Bạn thuộc hết các từ này.
Practise again to remember them even better. ⇒ Luyện lại để nhớ lâu hơn nhé.
Back to my words ⇒ Quay lại từ của tôi
Which word means: “{t}”? ⇒ Từ nào có nghĩa: “{}”?
Find the word “{t}”. ⇒ Tìm từ “{}”.
Listen. Which word do you hear? ⇒ Nghe nhé. Bạn nghe thấy từ nào?
Clue: ⇒ Gợi ý:
Music on or off ⇒ Bật hoặc tắt nhạc
Close the video ⇒ Đóng video
The unit experiment ⇒ Thí nghiệm của unit
Section {} lesson – {t} ⇒ Bài học phần {}: {}
Section {} video – {t} ⇒ Video phần {}: {}
Section {} lesson ({} check question(s) left) ⇒ Bài học phần {} (còn {} câu hỏi)
Core question {} ⇒ Câu cơ bản {}
Do your review questions ⇒ Làm câu ôn lại
See your results (awaiting marking) ⇒ Xem kết quả (đang chờ chấm)
Get your certificate ⇒ Nhận chứng chỉ
See your Unit {} results ⇒ Xem kết quả Unit {}
You passed {t}! ⇒ Bạn đã đạt {}!
Score {}% ⇒ Điểm {}%
Your Unit Test has been marked ⇒ Bài kiểm tra Unit của bạn đã được chấm
Preview – data stays in this browser ⇒ Bản xem thử: dữ liệu chỉ nằm trong trình duyệt này
Your courses have expired ⇒ Khoá học của bạn đã hết hạn
You did not study for a year, so your courses were closed. Buy a course again to continue. ⇒ Bạn không học trong một năm nên khoá học đã đóng. Mua lại để học tiếp.
You are enrolled in Cambridge Stage {} ⇒ Bạn đã đăng ký Cambridge Stage {}
Test checkout – no money was taken. ⇒ Thanh toán thử, không trừ tiền.
You passed the end-of-year exam (paper {})! ⇒ Bạn đã đạt đề cuối năm (đề {})!
Best: {} points ⇒ Cao nhất: {} điểm
Road with three lanes ⇒ Đường ba làn
Match each word with its meaning · {t} ⇒ Ghép từ với nghĩa · {}
Card ⇒ Thẻ
Hole ⇒ Hố
More free questions in lesson {} ⇒ Thêm câu miễn phí ở bài {}
Type or use the keypad ⇒ Gõ hoặc dùng bàn phím toán
Check how you typed it: use the keypad for powers, fractions and roots. ⇒ Xem lại cách gõ: dùng bàn phím toán cho số mũ, phân số và căn.
Keep going… (finish the empty box) ⇒ Tiếp đi… (điền nốt ô trống)
Maths keypad ⇒ Bàn phím toán
Show or hide the maths keypad ⇒ Hiện hoặc ẩn bàn phím toán
Your answer (maths) ⇒ Câu trả lời (toán)
# the experiment room
Start the experiment again from the beginning? The bench is cleared and the amounts change. ⇒ Làm lại thí nghiệm từ đầu? Bàn thí nghiệm được dọn sạch và số liệu thay đổi.
Turn your phone sideways for a bigger bench. ⇒ Xoay ngang điện thoại để bàn thí nghiệm to hơn.
Brilliant work, scientist! ⇒ Làm tốt lắm, nhà khoa học!
You did it – what a scientist! ⇒ Làm được rồi, đúng là nhà khoa học!
Fantastic experimenting! ⇒ Thí nghiệm tuyệt vời!
Super job in the lab! ⇒ Làm thí nghiệm giỏi lắm!
Experiment complete ⇒ Đã xong thí nghiệm
You reached every goal and passed the experiment. You are ready for the Unit Test – go and show what you know! ⇒ Bạn đã đạt mọi mục tiêu của thí nghiệm. Bạn sẵn sàng làm bài kiểm tra Unit rồi, cố lên nhé!
Let me show you. ⇒ Để mình chỉ cho nhé.
Goal reached: ⇒ Đã đạt mục tiêu:
Read the first goal, then try things on the bench. ⇒ Đọc mục tiêu đầu tiên, rồi thử trên bàn thí nghiệm.
The video could not load. Press "Play the guide" to see the steps on the bench. ⇒ Chưa tải được video. Bấm "Xem hướng dẫn" để xem từng bước trên bàn.
That is how it works. Now it is your turn. ⇒ Cách làm là như vậy. Giờ đến lượt bạn.
You put it down: {t}. ⇒ Bạn đã đặt xuống: {}.
You are holding: {t} ⇒ Bạn đang cầm: {}
The {t} does not go there. ⇒ Không đặt được ở đó: {}.
Now you can start. ⇒ Giờ bạn bắt đầu được rồi.
Stop! Put on the safety goggles first – this experiment uses chemicals or heat. ⇒ Khoan! Đeo kính bảo hộ trước, thí nghiệm này dùng hoá chất hoặc nhiệt.
Drag the goggles onto the scientist’s eyes. ⇒ Kéo kính vào mắt nhà khoa học.
Bunsen burner: tap to light or turn off ⇒ Đèn Bunsen: chạm để bật hoặc tắt
Notebook (fills in by itself) ⇒ Sổ ghi (tự điền)
Not there. Where does the {t} belong? ⇒ Không phải ở đó. Đặt vào đâu mới đúng: {}?
Fair test: ⇒ Phép thử công bằng:
Good – that is your prediction. Now plan a fair test. ⇒ Tốt, đó là dự đoán của bạn. Giờ lên kế hoạch một phép thử công bằng.
First choose your prediction. ⇒ Chọn dự đoán của bạn trước.
That would not be a fair test. ⇒ Như vậy chưa phải phép thử công bằng.
Drag a test here ⇒ Kéo một phép thử vào đây
Record the reading first. ⇒ Ghi số đo trước đã.
What does the meter show? ⇒ Đồng hồ chỉ bao nhiêu?
Read the meter: {t}. ⇒ Đọc đồng hồ: {}.
Look carefully at where the red bar stops on the scale. ⇒ Nhìn kỹ xem vạch đỏ dừng ở đâu trên thang đo.
Recorded. Test the next one. ⇒ Đã ghi. Thử cái tiếp theo nhé.
Your results: {t} ⇒ Kết quả của bạn: {}
You predicted: {t} ⇒ Bạn đã dự đoán: {}
Question {} of {}: {t} ⇒ Câu {}/{}: {}
Look at your results again. ⇒ Xem lại kết quả của bạn nhé.
Right! Next question. ⇒ Đúng! Câu tiếp theo.
Tap the answer you think is right. ⇒ Chạm vào đáp án bạn cho là đúng.
Which thing must stay the same every time? ⇒ Yếu tố nào phải giữ nguyên trong mọi lần thử?
Tap the number where the red bar stops. ⇒ Chạm vào số nơi vạch đỏ dừng lại.
Drag “{t}” into the test area. ⇒ Kéo “{}” vào khu thử.
Use your results to choose. ⇒ Dựa vào kết quả để chọn.
# a school
There are not enough free seats for all these names. Remove some names or ask Camday for more seats. ⇒ Không đủ chỗ trống cho tất cả các tên này. Bỏ bớt tên hoặc xin Camday thêm chỗ.
The licence has ended. Contact Camday to renew it. ⇒ Giấy phép đã hết hạn. Liên hệ Camday để gia hạn.
Write one full name per line (2 to 80 letters), at most 100 names at a time. ⇒ Mỗi dòng một họ tên đầy đủ (2 đến 80 chữ), mỗi lần tối đa 100 tên.
Only the school manager can do this. ⇒ Chỉ quản lý của trường làm được việc này.
Confirm that the school has the parents’ written agreement first. ⇒ Hãy xác nhận trường đã có văn bản đồng ý của phụ huynh trước.
This account is not part of a school. ⇒ Tài khoản này không thuộc trường nào.
This e-mail already has a Camday account. Use another e-mail. ⇒ Email này đã có tài khoản Camday. Hãy dùng email khác.
This login code is already used by another school. ⇒ Mã đăng nhập này đã có trường khác dùng.
Give the class a name and a stage from 1 to 9. ⇒ Đặt tên lớp và chọn Stage từ 1 đến 9.
Choose a teacher of your school. ⇒ Chọn một giáo viên của trường.
Seats cannot be fewer than the students who already have a login. ⇒ Số chỗ không được ít hơn số học sinh đã có tài khoản.
You cannot open this class. ⇒ Bạn không mở được lớp này.
Please check the form. ⇒ Hãy kiểm tra lại biểu mẫu.
Please write a valid e-mail. ⇒ Hãy viết đúng địa chỉ email.
Go to camday.academy and log in with: ⇒ Vào camday.academy và đăng nhập bằng:
Login: ⇒ Tên đăng nhập:
Password: ⇒ Mật khẩu:
Unit ⇒ Unit
Practice done % ⇒ % luyện tập đã làm
Reset password? ⇒ Đặt lại mật khẩu?
Move {t} to another class ⇒ Chuyển {} sang lớp khác
Remove {t}? ⇒ Xoá {}?
This deletes {t}'s login and all of their learning records. It cannot be undone. The seat becomes free again. ⇒ Việc này xoá tài khoản và toàn bộ kết quả học của {}. Không khôi phục được. Chỗ học trở thành chỗ trống.
No students in this class yet. ⇒ Lớp này chưa có học sinh.
The school has the parents’ written agreement for these students to use Camday, and answers for it. ⇒ Trường đã có văn bản đồng ý của phụ huynh cho các học sinh này dùng Camday và chịu trách nhiệm về việc đó.
That agreement also covers the AI tutor, photos of working and the microphone. ⇒ Văn bản đó gồm cả gia sư AI, ảnh bài làm và micro.
Stopped at {t}: {t} ⇒ Dừng ở {}: {}
Was due ⇒ Đã hết hạn
Due ⇒ Hạn nộp
Delete class test {t} ⇒ Xoá bài kiểm tra của lớp {}
Delete this class test? ⇒ Xoá bài kiểm tra này của lớp?
Who still needs to finish ({}) ⇒ Ai chưa làm xong ({})
Delete homework {t} ⇒ Xoá bài tập về nhà {}
Due date ⇒ Hạn nộp
Class test title ⇒ Tên bài kiểm tra
Unit {} class test ⇒ Bài kiểm tra của lớp, Unit {}
Loading the questions… ⇒ Đang tải câu hỏi…
The questions could not load. Try again. ⇒ Chưa tải được câu hỏi. Hãy thử lại.
No classes yet. Make the first one below. ⇒ Chưa có lớp nào. Tạo lớp đầu tiên ở bên dưới.
No class is given to you yet. Ask your school manager. ⇒ Bạn chưa được giao lớp nào. Hãy hỏi quản lý của trường.
Class made ⇒ Đã tạo lớp
Login for ⇒ Tài khoản của
The licence ended on ⇒ Giấy phép đã hết hạn ngày
Licence ended. ⇒ Giấy phép đã hết hạn.
It ended on {t}. Students cannot open their courses until it is renewed. Contact Camday to renew. ⇒ Giấy phép hết hạn ngày {}. Học sinh chưa mở được khoá học cho đến khi gia hạn. Liên hệ Camday để gia hạn.
""")
add("""
# the front page of a paper, tags, tiles
Normal ⇒ Thường
Grammar ⇒ Ngữ pháp
Many questions ask you to work something out from the information you are given. ⇒ Nhiều câu yêu cầu bạn suy luận từ thông tin cho sẵn.
Write your answer to each question in the space provided. ⇒ Viết câu trả lời vào chỗ trống của từng câu.
The number of marks for each part is shown in brackets [ ]. ⇒ Số điểm của từng phần ghi trong ngoặc vuông [ ].
Pass to complete Unit {} and earn +100 XP. Chosen and typed answers are marked the moment you hand the paper in; written answers are checked against the mark scheme, and a teacher marks them if needed. ⇒ Đạt bài này để hoàn thành Unit {} và nhận +100 XP. Câu chọn và câu gõ được chấm ngay khi nộp bài; câu tự luận được đối chiếu với thang điểm và giáo viên chấm khi cần.
Choose question {t} ⇒ Chọn câu {}
Bookmark question {t} ⇒ Đánh dấu câu {}
""")
add("""
Show your working: the mark scheme gives the method, then the answer. ⇒ Trình bày cách làm: thang điểm chấm cách làm trước, rồi đến đáp án.
Give units where a question asks for them. ⇒ Ghi đơn vị khi câu hỏi yêu cầu.
Listen, and answer while you listen. ⇒ Vừa nghe vừa trả lời.
You can play each recording twice. ⇒ Mỗi bài nghe được mở hai lần.
Check your spelling, grammar and punctuation at the end. ⇒ Cuối bài, kiểm tra lại chính tả, ngữ pháp và dấu câu.
""")
add("""
# the name of the browser tab, exam papers, reading a scale
Camday – {t} ⇒ Camday – {}
End-of-year Progress Check, {t} – Camday ⇒ Progress Check cuối năm, {} – Camday
Checkpoint papers, {t} – Camday ⇒ Đề Checkpoint, {} – Camday
Stage 6 and Stage 9 ⇒ Stage 6 và Stage 9
Cambridge Science Stage {} ⇒ Khoa học Cambridge Stage {}
Cambridge Mathematics Stage {} ⇒ Toán Cambridge Stage {}
Cambridge English as a Second Language Stage {} ⇒ Tiếng Anh (ESL) Cambridge Stage {}
End of Year (Progress Check): your best paper is {}%. You have sat {} paper. ⇒ Cuối năm (Progress Check): đề cao nhất của bạn đạt {}%. Bạn đã làm {} đề.
End of Year (Progress Check): your best paper is {}%. You have sat {} papers. ⇒ Cuối năm (Progress Check): đề cao nhất của bạn đạt {}%. Bạn đã làm {} đề.
End of Year (Progress Check): best complete set {}% ({t}). {} complete set and {} papers sat; best single paper {}% ({t}). ⇒ Cuối năm (Progress Check): bộ đề đủ hai bài cao nhất {}% ({}). Đã làm đủ {} bộ và {} đề; đề lẻ cao nhất {}% ({}).
End of Year (Progress Check): best complete set {}% ({t}). {} complete sets and {} papers sat; best single paper {}% ({t}). ⇒ Cuối năm (Progress Check): bộ đề đủ hai bài cao nhất {}% ({}). Đã làm đủ {} bộ và {} đề; đề lẻ cao nhất {}% ({}).
End of Year (Progress Check): best single paper {}% ({t}). Sit Paper 1 and Paper 2 of one set for a complete-set result. ⇒ Cuối năm (Progress Check): đề lẻ cao nhất {}% ({}). Làm cả Paper 1 và Paper 2 của một bộ để có kết quả trọn bộ.
Question {t}, answered ⇒ Câu {}, đã trả lời
Question {t}, saved for later ⇒ Câu {}, để lại làm sau
Question {t}, answered, saved for later ⇒ Câu {}, đã trả lời, để lại xem lại
Higher magnification → cells look bigger → FEWER cells fit across the field of view. ⇒ Độ phóng đại lớn hơn → tế bào trông to hơn → thị trường chứa ÍT tế bào hơn.
Magnification does not change what we see. ⇒ Độ phóng đại không làm thay đổi hình ta thấy.
Recorded: {t} – {t}. ⇒ Đã ghi: {}, {}.
Well done! {t}: {t}. ⇒ Giỏi lắm! {}: {}.
Not quite. Look where the top of the coloured bar is against the scale. Each line is {t}. ⇒ Chưa đúng. Nhìn xem đỉnh thanh màu nằm ở đâu trên thang đo. Mỗi vạch là {}.
Fill in every row with your own result. Check: {t} ⇒ Điền kết quả của bạn vào mọi dòng. Kiểm tra: {}
Save “{t}” ⇒ Lưu “{}”
Drag a thing to its place, or tap it and then tap the place. Slipped three times on a step? A hand will show you the next move. You can also press 👆 Show me at any time. ⇒ Kéo một vật vào chỗ của nó, hoặc chạm vào vật rồi chạm vào chỗ đặt. Sai ba lần ở một bước thì có bàn tay chỉ cho bạn. Bạn cũng có thể bấm 👆 Chỉ cho tôi bất cứ lúc nào.
""")
add("""
# a school
SCHOOL ⇒ TRƯỜNG HỌC
MANAGER ⇒ QUẢN LÝ
TEACHER ⇒ GIÁO VIÊN
Shown only now: give it to the teacher. For a new one, the teacher uses “Forgotten your password?” on the log-in page. ⇒ Chỉ hiện lần này: hãy đưa cho giáo viên. Cần mật khẩu mới, giáo viên bấm “Quên mật khẩu?” ở trang đăng nhập.
""")
add("""
# Maths Challenge, papers sat
Number and number theory ⇒ Số và số học
Geometry and measures ⇒ Hình học và đo lường
Logic and puzzles ⇒ Suy luận và câu đố
Algebra, patterns and sequences ⇒ Đại số, quy luật và dãy số
Counting and probability ⇒ Đếm và xác suất
Gold award ⇒ Giải Vàng
Silver award ⇒ Giải Bạc
Bronze award ⇒ Giải Đồng
Gold ⇒ Vàng
Silver ⇒ Bạc
Bronze ⇒ Đồng
History ⇒ Lịch sử làm bài
attempt {} ⇒ lần {}
you answered {t} ⇒ bạn trả lời {}
{} sat · best {}% ⇒ {} đề đã làm · cao nhất {}%
{} mark ⇒ {} điểm
Question {}, not right ⇒ Câu {}, chưa đúng
Question {}, right ⇒ Câu {}, đúng
Units to revise with the class: ⇒ Các unit cần ôn cùng lớp:
password ⇒ mật khẩu
Shown only now. ⇒ Chỉ hiện lần này.
""")
add("""
Q{} ⇒ Câu {}
""")
add("""
""")
add("""
{} of {} finished ⇒ {}/{} đã xong
{}% right first time ⇒ đúng ngay lần đầu {}%
{} parts ⇒ {} phần
{} check question ⇒ {} câu hỏi trong bài
{} check questions ⇒ {} câu hỏi trong bài
{} check question left in this lesson. ⇒ Còn {} câu hỏi trong bài này.
{} check questions left in this lesson. ⇒ Còn {} câu hỏi trong bài này.
Watch the grammar video ⇒ Xem video ngữ pháp
Extra film: {t} ⇒ Video thêm: {}
Card {} ⇒ Thẻ {}
Hole {} ⇒ Hố {}
""")
add("""
with Astro ⇒ cùng Astro
with Bao ⇒ cùng Bao
with Captain Pearl ⇒ cùng Captain Pearl
with Captain Shelly ⇒ cùng Captain Shelly
with Clawdia ⇒ cùng Clawdia
with Comet ⇒ cùng Comet
with Hop ⇒ cùng Hop
with Kiko ⇒ cùng Kiko
with Mango ⇒ cùng Mango
with Pip ⇒ cùng Pip
with Polly ⇒ cùng Polly
with Puddle ⇒ cùng Puddle
with Ranger Hoot ⇒ cùng Ranger Hoot
with Spike ⇒ cùng Spike
with Turbo ⇒ cùng Turbo
with Waddles ⇒ cùng Waddles
with Wally ⇒ cùng Wally
with Zib ⇒ cùng Zib
""")
