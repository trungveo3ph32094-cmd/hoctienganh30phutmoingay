# Lộ trình 52 tuần. Mỗi tuần: tiêu đề, giai đoạn, phát âm, 2 điểm ngữ pháp, chủ đề từ vựng, từ, nói, viết.
# Từ: "english|nghĩa"

PHASES = {
    1: "Giai đoạn 1 · Nền móng",
    2: "Giai đoạn 2 · Giao tiếp đơn giản",
    3: "Giai đoạn 3 · Tự tin phản xạ",
    4: "Giai đoạn 4 · Tiếng Anh cho nghề",
}

def W(ph, t, p, g1, g2, words, spk, wr):
    return dict(ph=ph, t=t, p=p, g1=g1, g2=g2, words=[w.split("|") for w in words.strip().split("\n")], spk=spk, wr=wr)

def G(n, e, *x):
    return dict(n=n, e=e, x=[s.split("|") for s in x])

WEEKS = [
W(1, "Chào hỏi và giới thiệu bản thân",
  "Bảng chữ cái A–Z và 6 nguyên âm ngắn /ɪ/ /e/ /æ/ /ʌ/ /ɒ/ /ʊ/ (sit, bed, cat, cup, hot, book)",
  G("Động từ to be: I am, you are, he/she/it is", "Dùng để nói ai là ai, ở đâu, thế nào. I → am; you/we/they → are; he/she/it → is. Viết tắt: I'm, you're, he's.",
    "I am Trung.|Tôi là Trung.", "She is a teacher.|Cô ấy là giáo viên.", "We are friends.|Chúng tôi là bạn."),
  G("To be phủ định và câu hỏi", "Phủ định thêm not: I'm not, he isn't, they aren't. Câu hỏi đảo to be lên đầu: Are you…? Is he…? Trả lời: Yes, I am. / No, I'm not.",
    "I'm not busy.|Tôi không bận.", "Are you a designer? Yes, I am.|Bạn là nhà thiết kế à? Đúng vậy.", "Is she from Hanoi?|Cô ấy đến từ Hà Nội phải không?"),
  """hello|xin chào
hi|chào (thân mật)
good morning|chào buổi sáng
good afternoon|chào buổi chiều
good evening|chào buổi tối
goodbye|tạm biệt
see you later|hẹn gặp lại
name|tên
my|của tôi
your|của bạn
nice to meet you|rất vui được gặp bạn
how are you|bạn khỏe không
fine|khỏe, ổn
thank you|cảm ơn
please|làm ơn, xin vui lòng
sorry|xin lỗi
excuse me|xin lỗi (khi làm phiền)
yes|có, vâng
no|không
I|tôi
you|bạn
he|anh ấy
she|cô ấy
we|chúng tôi
they|họ
friend|bạn bè
from|đến từ
Vietnam|Việt Nam
Vietnamese|người/tiếng Việt
English|tiếng Anh""",
  "Chào và giới thiệu tên, quê quán: Hello, my name is… I'm from…",
  "Viết 5 câu giới thiệu bản thân dùng I am / I'm from / Nice to meet you."),
W(1, "Số đếm, ngày tháng và thời gian",
  "6 nguyên âm dài và âm schwa: /iː/ /ɑː/ /ɔː/ /uː/ /ɜː/ /ə/ (see, car, door, food, bird, about)",
  G("Mạo từ a / an và danh từ số nhiều", "a trước âm phụ âm (a book), an trước âm nguyên âm (an apple). Số nhiều thường thêm -s/-es: book → books, box → boxes.",
    "I have a phone.|Tôi có một cái điện thoại.", "It's an idea.|Đó là một ý tưởng.", "Two books, three boxes.|Hai quyển sách, ba cái hộp."),
  G("This / that / these / those", "this (cái này, gần), that (cái kia, xa); số nhiều: these, those.",
    "This is my laptop.|Đây là máy tính của tôi.", "That is a big screen.|Kia là một cái màn hình lớn.", "These are my pens.|Đây là những cây bút của tôi."),
  """one|một
two|hai
three|ba
four|bốn
five|năm
six|sáu
seven|bảy
eight|tám
nine|chín
ten|mười
eleven|mười một
twelve|mười hai
twenty|hai mươi
hundred|trăm
thousand|nghìn
Monday|thứ Hai
Tuesday|thứ Ba
Wednesday|thứ Tư
Thursday|thứ Năm
Friday|thứ Sáu
Saturday|thứ Bảy
Sunday|Chủ nhật
today|hôm nay
tomorrow|ngày mai
yesterday|hôm qua
week|tuần
month|tháng
year|năm
time|thời gian, giờ
o'clock|giờ đúng""",
  "Nói số điện thoại, tuổi và giờ hiện tại: It's seven o'clock. I'm … years old.",
  "Viết lịch một tuần của bạn: On Monday I…, mỗi ngày một câu ngắn."),
W(1, "Gia đình",
  "8 nguyên âm đôi /eɪ/ /aɪ/ /ɔɪ/ /aʊ/ /əʊ/ /ɪə/ /eə/ /ʊə/ (day, my, boy, now, go, here, hair, tour)",
  G("Đại từ và tính từ sở hữu", "I → my, you → your, he → his, she → her, we → our, they → their. Tính từ sở hữu đứng trước danh từ.",
    "This is my mother.|Đây là mẹ tôi.", "His name is Nam.|Tên anh ấy là Nam.", "Their house is small.|Nhà của họ nhỏ."),
  G("Have / has (có)", "I/you/we/they have; he/she/it has. Câu hỏi: Do you have…? Does she have…?",
    "I have two sisters.|Tôi có hai chị gái.", "She has a cat.|Cô ấy có một con mèo.", "Do you have children?|Bạn có con không?"),
  """family|gia đình
father|bố
mother|mẹ
parents|bố mẹ
brother|anh/em trai
sister|chị/em gái
son|con trai
daughter|con gái
husband|chồng
wife|vợ
grandfather|ông
grandmother|bà
uncle|chú, bác, cậu
aunt|cô, dì, bác gái
cousin|anh chị em họ
child|đứa trẻ
children|những đứa trẻ
baby|em bé
old|già, cũ
young|trẻ
tall|cao
short|thấp, ngắn
kind|tốt bụng
funny|vui tính
love|yêu
live|sống
house|ngôi nhà
together|cùng nhau
only child|con một
married|đã kết hôn""",
  "Giới thiệu gia đình 4–5 câu: There are … people in my family.",
  "Viết đoạn 5 câu về một người trong gia đình bạn."),
W(1, "Công việc và nghề nghiệp",
  "Phụ âm cặp bật hơi /p/–/b/, /t/–/d/, /k/–/g/ và âm cuối (cap/cab, cat/cad, back/bag)",
  G("Hiện tại đơn: câu khẳng định", "Diễn tả thói quen, sự thật, công việc thường ngày. I/you/we/they + V nguyên mẫu.",
    "I work in an office.|Tôi làm việc ở văn phòng.", "We design books.|Chúng tôi thiết kế sách.", "They teach English.|Họ dạy tiếng Anh."),
  G("Ngôi thứ ba số ít thêm -s / -es", "He/she/it + V-s: works, makes. Động từ tận cùng o, s, sh, ch, x thêm -es: goes, watches. Phụ âm + y → ies: study → studies.",
    "She works at a school.|Cô ấy làm ở một trường học.", "He watches tutorials.|Anh ấy xem các video hướng dẫn.", "My boss goes to work at 8.|Sếp tôi đi làm lúc 8 giờ."),
  """job|công việc
work|làm việc
office|văn phòng
company|công ty
designer|nhà thiết kế
teacher|giáo viên
student|học sinh, sinh viên
doctor|bác sĩ
engineer|kỹ sư
manager|quản lý
boss|sếp
colleague|đồng nghiệp
customer|khách hàng
meeting|cuộc họp
project|dự án
computer|máy tính
email|thư điện tử
phone|điện thoại
busy|bận
free|rảnh, miễn phí
start|bắt đầu
finish|kết thúc
make|làm, tạo ra
design|thiết kế
write|viết
read|đọc
help|giúp đỡ
need|cần
salary|lương
team|nhóm""",
  "Nói về công việc: I'm a graphic designer. I work at… I design…",
  "Viết 5 câu về công việc hằng ngày của bạn bằng thì hiện tại đơn."),
W(1, "Thói quen hằng ngày",
  "Phụ âm /f/ /v/ /θ/ /ð/ /s/ /z/ (fan/van, think/this, sip/zip)",
  G("Hiện tại đơn: phủ định với do not / does not", "I/you/we/they don't + V; he/she/it doesn't + V (động từ trở về nguyên mẫu).",
    "I don't drink coffee.|Tôi không uống cà phê.", "She doesn't work on Sunday.|Cô ấy không làm việc vào Chủ nhật.", "We don't watch TV.|Chúng tôi không xem TV."),
  G("Câu hỏi Yes/No với Do / Does", "Do + I/you/we/they + V? Does + he/she/it + V? Trả lời: Yes, I do. / No, she doesn't.",
    "Do you get up early?|Bạn có dậy sớm không?", "Does he cook?|Anh ấy có nấu ăn không?", "Yes, I do. No, he doesn't.|Có. Không."),
  """get up|thức dậy
wake up|tỉnh giấc
have breakfast|ăn sáng
have lunch|ăn trưa
have dinner|ăn tối
brush teeth|đánh răng
take a shower|tắm vòi sen
go to work|đi làm
go home|về nhà
go to bed|đi ngủ
sleep|ngủ
cook|nấu ăn
clean|dọn dẹp
watch TV|xem TV
listen to music|nghe nhạc
read a book|đọc sách
study|học
exercise|tập thể dục
walk|đi bộ
drive|lái xe
always|luôn luôn
usually|thường xuyên
often|hay, thường
sometimes|thỉnh thoảng
never|không bao giờ
every day|mỗi ngày
morning|buổi sáng
afternoon|buổi chiều
evening|buổi tối
night|ban đêm""",
  "Kể một ngày của bạn: I usually get up at… Then I…",
  "Viết 5 câu về thói quen, có ít nhất 2 câu phủ định."),
W(1, "Nhà cửa và đồ vật",
  "Phụ âm /ʃ/ /ʒ/ /tʃ/ /dʒ/ /h/ (ship, vision, chair, job, house)",
  G("There is / There are", "There is + danh từ số ít; There are + danh từ số nhiều. Câu hỏi: Is there…? Are there…?",
    "There is a desk in my room.|Có một cái bàn trong phòng tôi.", "There are two windows.|Có hai cửa sổ.", "Is there a printer?|Có máy in không?"),
  G("Giới từ nơi chốn", "in (trong), on (trên, tiếp xúc), under (dưới), next to (bên cạnh), between (ở giữa), behind (phía sau), in front of (phía trước).",
    "The book is on the table.|Quyển sách ở trên bàn.", "The cat is under the chair.|Con mèo ở dưới ghế.", "The lamp is next to the bed.|Cái đèn ở cạnh giường."),
  """room|phòng
bedroom|phòng ngủ
kitchen|nhà bếp
bathroom|phòng tắm
living room|phòng khách
door|cửa ra vào
window|cửa sổ
table|cái bàn
desk|bàn làm việc
chair|cái ghế
bed|giường
sofa|ghế sô pha
lamp|đèn bàn
shelf|cái kệ
book|quyển sách
cup|cái cốc
bag|cái túi
key|chìa khóa
clock|đồng hồ
picture|bức tranh
wall|bức tường
floor|sàn nhà
in|trong
on|trên
under|dưới
next to|bên cạnh
between|ở giữa
behind|phía sau
in front of|phía trước
apartment|căn hộ""",
  "Mô tả phòng làm việc: There is… There are… on/under/next to…",
  "Viết 5 câu mô tả căn phòng bạn đang ngồi."),
W(1, "Ăn uống và mua sắm",
  "Phụ âm /m/ /n/ /ŋ/ /l/ /r/ /w/ /j/ (map, nap, sing, light, right, wet, yes)",
  G("Danh từ đếm được và không đếm được; some / any", "Đếm được: an apple, two apples. Không đếm được: water, rice, money (không thêm -s). some cho câu khẳng định, any cho câu phủ định và câu hỏi.",
    "I want some water.|Tôi muốn một ít nước.", "There aren't any eggs.|Không còn quả trứng nào.", "Do you have any rice?|Bạn có gạo không?"),
  G("How much / How many", "How many + danh từ đếm được số nhiều; How much + danh từ không đếm được, và để hỏi giá.",
    "How many apples do you want?|Bạn muốn bao nhiêu quả táo?", "How much water do you drink?|Bạn uống bao nhiêu nước?", "How much is this?|Cái này giá bao nhiêu?"),
  """food|đồ ăn
drink|đồ uống; uống
water|nước
coffee|cà phê
tea|trà
milk|sữa
rice|cơm, gạo
bread|bánh mì
egg|quả trứng
meat|thịt
chicken|thịt gà
fish|cá
vegetable|rau
fruit|hoa quả
apple|quả táo
banana|quả chuối
sugar|đường
salt|muối
hungry|đói
thirsty|khát
delicious|ngon
buy|mua
sell|bán
pay|trả tiền
price|giá
money|tiền
cheap|rẻ
expensive|đắt
shop|cửa hàng
market|chợ""",
  "Đóng vai gọi đồ uống: Can I have a coffee, please? How much is it?",
  "Viết danh sách đi chợ và 5 câu với some / any."),
W(1, "Mô tả và ôn tập giai đoạn 1",
  "Trọng âm từ (DEsign, deSIGN-er, comPUter) và nối âm cơ bản (an apple, turn off)",
  G("Tính từ và vị trí của tính từ", "Tính từ đứng trước danh từ (a red bag) hoặc sau to be (The bag is red). Tính từ không thêm -s.",
    "She has a beautiful voice.|Cô ấy có giọng hát hay.", "This design is simple.|Thiết kế này đơn giản.", "They are happy.|Họ vui."),
  G("Câu hỏi Wh-", "What (cái gì), Where (ở đâu), Who (ai), When (khi nào), Why (tại sao), How (thế nào). Wh- + to be / do / does + chủ ngữ…?",
    "What do you do?|Bạn làm nghề gì?", "Where do you live?|Bạn sống ở đâu?", "Why do you learn English?|Tại sao bạn học tiếng Anh?"),
  """red|màu đỏ
blue|màu xanh dương
green|màu xanh lá
yellow|màu vàng
black|màu đen
white|màu trắng
orange|màu cam
pink|màu hồng
purple|màu tím
brown|màu nâu
gray|màu xám
big|to, lớn
small|nhỏ
new|mới
beautiful|đẹp
ugly|xấu
happy|vui
sad|buồn
easy|dễ
difficult|khó
good|tốt
bad|tệ
hot|nóng
cold|lạnh
fast|nhanh
slow|chậm
simple|đơn giản
modern|hiện đại
clean|sạch
favorite|yêu thích""",
  "Tự giới thiệu 1 phút: tên, quê, gia đình, công việc, thói quen, sở thích.",
  "Viết đoạn 8 câu giới thiệu bản thân, dùng lại ngữ pháp của 8 tuần."),
# ---------- Giai đoạn 2 ----------
W(2, "Thời tiết và các mùa", "Ngữ điệu câu hỏi Yes/No (lên giọng) và Wh- (xuống giọng)",
  G("Hiện tại tiếp diễn", "Việc đang xảy ra lúc nói: am/is/are + V-ing.", "It is raining now.|Trời đang mưa.", "I'm learning English.|Tôi đang học tiếng Anh."),
  G("Hiện tại tiếp diễn: phủ định và câu hỏi", "isn't / aren't + V-ing; Are you + V-ing?", "She isn't working today.|Hôm nay cô ấy không làm việc.", "What are you doing?|Bạn đang làm gì?"),
  "weather|thời tiết\nsunny|nắng\nrainy|mưa\ncloudy|nhiều mây\nwindy|có gió\nstorm|bão\nspring|mùa xuân\nsummer|mùa hè\nautumn|mùa thu\nwinter|mùa đông\nwarm|ấm\ncool|mát",
  "Mô tả thời tiết hôm nay và bạn đang làm gì.", "Viết 5 câu về những gì mọi người quanh bạn đang làm."),
W(2, "Quần áo và mua sắm", "Âm cuối -s/-es: /s/ /z/ /ɪz/ (cats, dogs, boxes)",
  G("So sánh hiện tại đơn và hiện tại tiếp diễn", "Hiện tại đơn: thói quen; hiện tại tiếp diễn: đang xảy ra.", "I usually wear jeans, but today I'm wearing a suit.|Tôi thường mặc quần bò, nhưng hôm nay tôi mặc vest."),
  G("Can I…? / Could I…? xin phép lịch sự", "Can I try it on? Could I pay by card?", "Can I try this on?|Tôi mặc thử được không?", "Could I have a bag, please?|Cho tôi xin một cái túi được không?"),
  "shirt|áo sơ mi\nT-shirt|áo phông\njeans|quần bò\ndress|váy liền\nshoes|giày\njacket|áo khoác\nsize|cỡ\ntry on|mặc thử\nfit|vừa\nwear|mặc\ndiscount|giảm giá\nreceipt|hóa đơn",
  "Đóng vai mua áo: hỏi size, giá, xin thử.", "Viết đoạn 5 câu mô tả trang phục hôm nay."),
W(2, "Đi lại và chỉ đường", "Âm /θ/ và /ð/ trong câu (the, this, think, three)",
  G("Câu mệnh lệnh", "Dùng V nguyên mẫu đầu câu; phủ định Don't + V.", "Turn left at the corner.|Rẽ trái ở góc phố.", "Don't cross here.|Đừng băng qua đây."),
  G("Giới từ chỉ hướng", "go straight, turn left/right, across from, along, past.", "Go along this street.|Đi dọc con phố này.", "It's across from the bank.|Nó đối diện ngân hàng."),
  "street|con phố\nroad|con đường\ncorner|góc phố\nturn left|rẽ trái\nturn right|rẽ phải\ngo straight|đi thẳng\nmap|bản đồ\nbus stop|trạm xe buýt\nstation|nhà ga\nairport|sân bay\nnear|gần\nfar|xa",
  "Chỉ đường từ nhà bạn đến chỗ làm.", "Viết hướng dẫn 5 bước đi từ cửa nhà đến quán cà phê gần nhất."),
W(2, "Sở thích và thời gian rảnh", "Nối âm phụ âm + nguyên âm (like it, play a game)",
  G("like / love / enjoy / hate + V-ing", "Sau các động từ chỉ sở thích dùng V-ing.", "I love drawing.|Tôi thích vẽ.", "She enjoys reading.|Cô ấy thích đọc sách."),
  G("Trạng từ tần suất", "always, usually, often, sometimes, rarely, never; đứng trước động từ thường, sau to be.", "I often go swimming.|Tôi hay đi bơi.", "He is never late.|Anh ấy không bao giờ đến muộn."),
  "hobby|sở thích\nfree time|thời gian rảnh\ndraw|vẽ\npaint|vẽ màu\nphotography|nhiếp ảnh\ntravel|du lịch\nmovie|phim\ngame|trò chơi\nsport|thể thao\nswim|bơi\nenjoy|thích, tận hưởng\nweekend|cuối tuần",
  "Kể về sở thích và tần suất bạn làm nó.", "Viết 5 câu về cuối tuần lý tưởng của bạn."),
W(2, "Quá khứ: was / were", "Phát âm was /wəz/, were /wə/ khi nói nhanh",
  G("Quá khứ của to be", "I/he/she/it was; you/we/they were. Phủ định wasn't/weren't.", "I was at home yesterday.|Hôm qua tôi ở nhà.", "They weren't busy.|Họ không bận."),
  G("Câu hỏi với was / were", "Was she…? Were you…? Where were you?", "Were you tired?|Bạn có mệt không?", "Where was the meeting?|Cuộc họp ở đâu?"),
  "last night|tối qua\nlast week|tuần trước\nago|cách đây\nborn|được sinh ra\nchildhood|tuổi thơ\nschool|trường học\nclassmate|bạn cùng lớp\nhometown|quê nhà\ntired|mệt\nexcited|háo hức\nbored|chán\nwhen I was young|khi tôi còn nhỏ",
  "Kể bạn ở đâu và cảm thấy thế nào hôm qua.", "Viết 5 câu về tuổi thơ của bạn với was/were."),
W(2, "Kể chuyện cuối tuần", "Đuôi -ed: /t/ /d/ /ɪd/ (worked, played, wanted)",
  G("Quá khứ đơn: động từ có quy tắc", "V + -ed cho mọi ngôi.", "I watched a film.|Tôi đã xem một bộ phim.", "We visited my parents.|Chúng tôi đã thăm bố mẹ tôi."),
  G("Quá khứ đơn: phủ định và câu hỏi", "didn't + V nguyên mẫu; Did you + V?", "I didn't work on Saturday.|Thứ Bảy tôi không làm việc.", "Did you enjoy it?|Bạn có thích không?"),
  "visit|thăm\nplay|chơi\nwatch|xem\nwalk|đi bộ\nclean|dọn dẹp\nrelax|thư giãn\nstay|ở lại\nfinish|hoàn thành\nstart|bắt đầu\ninvite|mời\nparty|bữa tiệc\nweekend|cuối tuần",
  "Kể cuối tuần vừa rồi trong 1 phút.", "Viết nhật ký 5 câu về hôm qua."),
W(2, "Du lịch", "Trọng âm câu: nhấn từ mang nghĩa (I WENT to DA NANG last SUMMER)",
  G("Quá khứ đơn: động từ bất quy tắc (nhóm 1)", "go-went, see-saw, eat-ate, take-took, buy-bought, have-had.", "I went to Da Nang.|Tôi đã đi Đà Nẵng.", "We ate seafood.|Chúng tôi đã ăn hải sản."),
  G("Quá khứ đơn: bất quy tắc (nhóm 2)", "get-got, make-made, come-came, feel-felt, fly-flew, sleep-slept.", "I felt great.|Tôi thấy rất tuyệt.", "We flew to Hanoi.|Chúng tôi đã bay ra Hà Nội."),
  "trip|chuyến đi\nholiday|kỳ nghỉ\nhotel|khách sạn\nbeach|bãi biển\nmountain|núi\nticket|vé\npassport|hộ chiếu\nluggage|hành lý\nbook|đặt (phòng, vé)\nflight|chuyến bay\ntourist|khách du lịch\nsouvenir|quà lưu niệm",
  "Kể chuyến đi đáng nhớ nhất của bạn.", "Viết 6 câu về một chuyến du lịch, dùng 6 động từ bất quy tắc."),
W(2, "Kế hoạch tương lai", "Phát âm going to → gonna, I will → I'll",
  G("Be going to", "Kế hoạch đã định: am/is/are going to + V.", "I'm going to learn InDesign scripting.|Tôi sẽ học viết script InDesign.", "She's going to travel next month.|Tháng sau cô ấy sẽ đi du lịch."),
  G("Will", "Quyết định ngay lúc nói, dự đoán, lời hứa: will + V.", "I'll call you later.|Tôi sẽ gọi cho bạn sau.", "It will rain tomorrow.|Mai trời sẽ mưa."),
  "plan|kế hoạch\nfuture|tương lai\nnext week|tuần sau\nnext year|năm sau\ngoal|mục tiêu\ndream|ước mơ\npromise|hứa\nhope|hy vọng\nmaybe|có lẽ\nsoon|sớm thôi\nprepare|chuẩn bị\ndecide|quyết định",
  "Nói 3 mục tiêu của bạn trong năm tới.", "Viết kế hoạch tuần sau 5 câu với going to."),
W(2, "Giới thiệu nghề thiết kế và ôn tập", "Shadowing đoạn tự giới thiệu, chú ý ngữ điệu và ngắt nghỉ",
  G("Ôn 4 thì: hiện tại đơn, hiện tại tiếp diễn, quá khứ đơn, tương lai", "Chọn thì theo thời gian: thói quen / đang làm / đã làm / sẽ làm.", "I design books. Now I'm working on a new cover. Last year I made 20 books. Next year I will build an automation system.|Tôi thiết kế sách. Giờ tôi đang làm một bìa mới. Năm ngoái tôi làm 20 cuốn. Năm sau tôi sẽ xây hệ thống tự động."),
  G("Từ nối câu đơn giản", "and, but, so, because, then.", "I like design because it is creative.|Tôi thích thiết kế vì nó sáng tạo."),
  "graphic designer|nhà thiết kế đồ họa\nbook cover|bìa sách\nlayout|bố cục, dàn trang\nposter|áp phích\nbanner|băng rôn quảng cáo\nbrand|thương hiệu\nclient|khách hàng\nfeedback|phản hồi\ndeadline|hạn chót\ndraft|bản nháp\nfinal|bản cuối\ncreative|sáng tạo",
  "Tự giới thiệu 2 phút về bản thân và nghề thiết kế; ghi âm và nghe lại.", "Viết đoạn 10 câu về công việc thiết kế, dùng đủ 4 thì."),
# ---------- Giai đoạn 3 ----------
W(3, "Sức khỏe", "Âm /ʃ/ và /s/ (she/see, shoe/sue)",
  G("Can / could (khả năng)", "can + V (hiện tại), could + V (quá khứ).", "I can swim.|Tôi biết bơi.", "I couldn't sleep last night.|Tối qua tôi không ngủ được."),
  G("Should / shouldn't (lời khuyên)", "should + V.", "You should drink more water.|Bạn nên uống nhiều nước hơn.", "You shouldn't stay up late.|Bạn không nên thức khuya."),
  "health|sức khỏe\nheadache|đau đầu\nfever|sốt\ncough|ho\nsick|ốm\nmedicine|thuốc\nhospital|bệnh viện\nrest|nghỉ ngơi\nhealthy|khỏe mạnh\ndiet|chế độ ăn\nstress|căng thẳng\nback pain|đau lưng",
  "Khuyên một đồng nghiệp hay ngồi máy tính quá lâu.", "Viết 5 lời khuyên sức khỏe cho dân thiết kế."),
W(3, "Cảm xúc", "Ngữ điệu thể hiện cảm xúc: ngạc nhiên, vui, buồn",
  G("Tính từ -ed và -ing", "-ed: cảm xúc của người (bored); -ing: tính chất gây ra cảm xúc (boring).", "I'm interested in typography.|Tôi hứng thú với typography.", "This video is interesting.|Video này thú vị."),
  G("make + người + tính từ", "Diễn tả điều gì làm ai đó cảm thấy thế nào.", "Good design makes me happy.|Thiết kế đẹp làm tôi vui."),
  "feeling|cảm xúc\nangry|tức giận\nworried|lo lắng\nnervous|hồi hộp\nproud|tự hào\nsurprised|ngạc nhiên\nconfused|bối rối\nrelaxed|thoải mái\ndisappointed|thất vọng\nexcited|phấn khích\ncalm|bình tĩnh\nstressed|căng thẳng",
  "Kể một lần bạn rất tự hào về sản phẩm của mình.", "Viết nhật ký 5 câu về cảm xúc hôm nay."),
W(3, "Nhà hàng và lời mời", "Âm /w/ trong would, want, wine",
  G("Would like", "Cách nói lịch sự của want: would like + N / to V.", "I'd like a table for two.|Tôi muốn đặt bàn cho hai người.", "Would you like some tea?|Bạn có muốn uống trà không?"),
  G("Lời mời và đáp lại", "Would you like to…? / Let's… / How about + V-ing? Đáp: I'd love to. / Sorry, I can't.", "How about going for lunch?|Đi ăn trưa nhé?"),
  "menu|thực đơn\norder|gọi món\nwaiter|phục vụ\nbill|hóa đơn\nreservation|đặt chỗ\nstarter|món khai vị\nmain course|món chính\ndessert|tráng miệng\nspicy|cay\nvegetarian|ăn chay\ntip|tiền boa\nrecommend|gợi ý",
  "Đóng vai gọi món với AI trong vai phục vụ.", "Viết tin nhắn mời bạn đi ăn tối, 5 câu."),
W(3, "So sánh hơn", "Âm /ə/ trong -er, than (bigger than)",
  G("So sánh hơn với tính từ ngắn", "adj-er + than: cheaper than, bigger than.", "This font is bolder than that one.|Phông này đậm hơn phông kia."),
  G("So sánh hơn với tính từ dài", "more + adj + than; bất quy tắc: good-better, bad-worse.", "This layout is more modern.|Bố cục này hiện đại hơn.", "Version B is better.|Bản B tốt hơn."),
  "compare|so sánh\nbetter|tốt hơn\nworse|tệ hơn\ncheaper|rẻ hơn\nbigger|to hơn\nlighter|nhẹ hơn, sáng hơn\ndarker|tối hơn\nclearer|rõ hơn\nmore expensive|đắt hơn\nless|ít hơn\ndifference|sự khác biệt\nsimilar|tương tự",
  "So sánh hai phương án thiết kế bìa sách.", "Viết 6 câu so sánh hai thành phố bạn biết."),
W(3, "So sánh nhất", "Âm /st/ cuối từ (best, biggest)",
  G("So sánh nhất", "the + adj-est; the most + adj; best, worst.", "It's the best book of the year.|Đó là cuốn sách hay nhất năm."),
  G("as … as (so sánh bằng)", "as + adj + as; not as … as.", "This printer is as fast as that one.|Máy in này nhanh bằng máy kia."),
  "best|tốt nhất\nworst|tệ nhất\nthe most popular|phổ biến nhất\nthe biggest|lớn nhất\nfamous|nổi tiếng\nfavorite|yêu thích\nranking|bảng xếp hạng\nwinner|người thắng\nchoose|chọn\nperfect|hoàn hảo\nunique|độc đáo\naverage|trung bình",
  "Nói về cuốn sách đẹp nhất bạn từng thiết kế.", "Viết top 5 thứ bạn thích nhất, mỗi thứ một câu."),
W(3, "Kinh nghiệm sống", "Rút gọn I've, she's, haven't",
  G("Hiện tại hoàn thành: kinh nghiệm", "have/has + V3; ever, never.", "Have you ever been to Japan?|Bạn đã từng đến Nhật chưa?", "I've never used Figma.|Tôi chưa bao giờ dùng Figma."),
  G("already / yet / just", "already (rồi), yet (chưa, cuối câu phủ định/câu hỏi), just (vừa mới).", "I've just finished the cover.|Tôi vừa làm xong bìa.", "Have you sent it yet?|Bạn gửi chưa?"),
  "experience|kinh nghiệm\never|đã từng\nnever|chưa bao giờ\nalready|đã rồi\nyet|chưa\njust|vừa mới\nachieve|đạt được\nlearn|học được\ntry|thử\nsucceed|thành công\nfail|thất bại\nskill|kỹ năng",
  "Hỏi đáp với AI: Have you ever…? 10 câu.", "Viết 5 điều bạn đã từng và chưa từng làm."),
W(3, "Hiện tại hoàn thành và quá khứ đơn", "Phân biệt /ɪ/ và /iː/ trong since, been",
  G("for / since", "for + khoảng thời gian; since + mốc thời gian.", "I've worked here for 5 years.|Tôi làm ở đây được 5 năm.", "I've lived here since 2020.|Tôi sống ở đây từ năm 2020."),
  G("Hiện tại hoàn thành hay quá khứ đơn", "Quá khứ đơn có thời điểm cụ thể (yesterday, in 2020); hiện tại hoàn thành không nói thời điểm hoặc kéo dài đến nay.", "I finished it yesterday.|Tôi làm xong hôm qua.", "I have finished it.|Tôi đã làm xong rồi."),
  "since|kể từ\nfor|trong khoảng\nrecently|gần đây\nso far|cho đến nay\nalready|đã rồi\ncareer|sự nghiệp\nexperience|kinh nghiệm\nimprove|cải thiện\nchange|thay đổi\nprogress|tiến bộ\nlately|dạo gần đây\nmonth|tháng",
  "Kể quá trình bạn làm nghề thiết kế đến nay.", "Viết 6 câu: 3 câu HTHT, 3 câu QKĐ về sự nghiệp."),
W(3, "Công nghệ và mạng xã hội", "Từ công nghệ hay đọc sai: Wi-Fi, app, data, software",
  G("must / have to", "must: bắt buộc từ người nói; have to: bắt buộc do quy định bên ngoài.", "I have to finish by Friday.|Tôi phải xong trước thứ Sáu."),
  G("don't have to / mustn't", "don't have to: không cần; mustn't: cấm.", "You don't have to pay.|Bạn không cần trả tiền.", "You mustn't share the password.|Bạn không được chia sẻ mật khẩu."),
  "app|ứng dụng\nsoftware|phần mềm\nupdate|cập nhật\ndownload|tải xuống\nupload|tải lên\npassword|mật khẩu\naccount|tài khoản\npost|đăng bài\nshare|chia sẻ\nfollower|người theo dõi\nonline|trực tuyến\nsettings|cài đặt",
  "Nói về 3 ứng dụng bạn dùng mỗi ngày.", "Viết nội quy 5 điều khi dùng máy tính ở văn phòng."),
W(3, "Tin tức và sự việc", "Ngữ điệu kể chuyện, ngắt nghỉ ở mệnh đề",
  G("Quá khứ tiếp diễn", "was/were + V-ing: việc đang diễn ra tại một thời điểm trong quá khứ.", "I was working at 9 last night.|9 giờ tối qua tôi đang làm việc."),
  G("when / while", "Việc đang diễn ra (QKTD) bị việc khác xen vào (QKĐ).", "While I was printing, the power went off.|Khi tôi đang in thì mất điện."),
  "news|tin tức\nhappen|xảy ra\naccident|tai nạn\nsuddenly|đột nhiên\nwhile|trong khi\nreport|bản tin, báo cáo\nheadline|tiêu đề\narticle|bài báo\nevent|sự kiện\nwitness|nhân chứng\nreason|lý do\nresult|kết quả",
  "Kể một sự cố đã xảy ra khi bạn đang làm việc.", "Viết lại một tin tức ngắn bằng 5 câu."),
W(3, "Môi trường", "Âm /v/ và /w/ (very, well, environment)",
  G("Câu điều kiện loại 1", "If + hiện tại đơn, will + V: điều có thể xảy ra.", "If it rains, I'll stay home.|Nếu trời mưa, tôi sẽ ở nhà."),
  G("unless", "unless = if not.", "Unless you practice, you won't improve.|Nếu không luyện tập, bạn sẽ không tiến bộ."),
  "environment|môi trường\npollution|ô nhiễm\nrecycle|tái chế\nwaste|rác thải\nplastic|nhựa\nenergy|năng lượng\nsave|tiết kiệm\nprotect|bảo vệ\nclimate|khí hậu\ntree|cây\npaper|giấy\nreduce|giảm",
  "Nói 3 việc bạn làm để bảo vệ môi trường.", "Viết 5 câu điều kiện loại 1 về việc học."),
W(3, "Ước mơ và giả định", "Rút gọn I'd, wouldn't",
  G("Câu điều kiện loại 2", "If + quá khứ đơn, would + V: giả định không có thật ở hiện tại.", "If I had more time, I would learn Python.|Nếu có nhiều thời gian hơn, tôi sẽ học Python."),
  G("I wish + quá khứ đơn", "Ước điều trái với hiện tại.", "I wish I spoke English fluently.|Ước gì tôi nói tiếng Anh trôi chảy."),
  "wish|ước\nimagine|tưởng tượng\nrich|giàu\nfamous|nổi tiếng\nabroad|nước ngoài\nown|sở hữu\nopportunity|cơ hội\nchoice|lựa chọn\nif I were you|nếu tôi là bạn\nlottery|xổ số\nfreedom|tự do\nlifestyle|lối sống",
  "Trả lời: If you had one year off, what would you do?", "Viết 5 câu I wish và 5 câu điều kiện loại 2."),
W(3, "Học tập và khóa học", "Trọng âm từ ghép: ONline course, HOMEwork",
  G("Bị động thì hiện tại", "am/is/are + V3 (+ by…).", "The course is taught online.|Khóa học được dạy trực tuyến.", "Books are printed in Hanoi.|Sách được in ở Hà Nội."),
  G("Khi nào dùng bị động", "Khi người làm không quan trọng hoặc không biết.", "English is spoken everywhere.|Tiếng Anh được nói ở khắp nơi."),
  "course|khóa học\nlesson|bài học\nexam|kỳ thi\ncertificate|chứng chỉ\nlecture|bài giảng\nonline|trực tuyến\nassignment|bài tập\ngrade|điểm số\nrevise|ôn tập\nskill|kỹ năng\nknowledge|kiến thức\npractice|luyện tập",
  "Mô tả một khóa e-learning bạn muốn làm.", "Viết 5 câu bị động về quy trình làm một khóa học."),
W(3, "Quy trình sản xuất", "Đọc rõ đuôi V3: printed, made, designed",
  G("Bị động thì quá khứ", "was/were + V3.", "The book was designed in 2025.|Cuốn sách được thiết kế năm 2025."),
  G("Mô tả quy trình: first, next, then, finally", "Dùng bị động + từ nối thứ tự.", "First, the text is edited. Then it is laid out.|Đầu tiên văn bản được biên tập. Sau đó được dàn trang."),
  "process|quy trình\nstep|bước\nproduce|sản xuất\nprint|in\nedit|biên tập\ncheck|kiểm tra\napprove|duyệt\npublish|xuất bản\ndeliver|giao hàng\nquality|chất lượng\nfirst|đầu tiên\nfinally|cuối cùng",
  "Trình bày quy trình làm một cuốn sách từ bản thảo đến in.", "Viết quy trình 6 bước sản xuất sách bằng câu bị động."),
W(3, "Mô tả người và vật", "Âm /h/ (who, whose) và âm câm",
  G("Mệnh đề quan hệ who / which / that", "who cho người, which cho vật, that cho cả hai.", "She's the designer who made this logo.|Cô ấy là nhà thiết kế đã làm logo này.", "This is the font which I like.|Đây là phông chữ mà tôi thích."),
  G("where / whose", "where cho nơi chốn, whose cho sở hữu.", "That's the shop where I buy paper.|Đó là cửa hàng nơi tôi mua giấy."),
  "appearance|ngoại hình\npersonality|tính cách\nfriendly|thân thiện\nhard-working|chăm chỉ\npatient|kiên nhẫn\nconfident|tự tin\nshy|nhút nhát\nhonest|trung thực\nsmart|thông minh\ncreative|sáng tạo\ncareful|cẩn thận\nreliable|đáng tin cậy",
  "Mô tả một đồng nghiệp bạn quý.", "Viết 5 câu có mệnh đề quan hệ về công việc."),
W(3, "Điện thoại và email", "Đánh vần tên, email qua điện thoại",
  G("Câu gián tiếp cơ bản", "said (that) + lùi thì: is → was, will → would.", "She said she was busy.|Cô ấy nói cô ấy bận."),
  G("Câu hỏi gián tiếp lịch sự", "Could you tell me where…? Do you know if…?", "Could you tell me when the meeting starts?|Bạn có thể cho tôi biết khi nào cuộc họp bắt đầu không?"),
  "call|gọi điện\nmessage|tin nhắn\nhold on|giữ máy\nspeak|nói\nleave a message|để lại lời nhắn\nattachment|tệp đính kèm\nreply|trả lời\nforward|chuyển tiếp\nsubject|tiêu đề\nregards|trân trọng\nconfirm|xác nhận\nschedule|lịch",
  "Đóng vai gọi điện hẹn lịch họp với khách hàng.", "Viết email 5 câu xác nhận lịch họp."),
W(3, "Phỏng vấn xin việc", "Ngữ điệu câu hỏi đuôi",
  G("Câu hỏi đuôi", "Khẳng định → đuôi phủ định và ngược lại.", "You're a designer, aren't you?|Bạn là nhà thiết kế phải không?"),
  G("Nói về điểm mạnh, điểm yếu", "I'm good at… / I'm working on…", "I'm good at layout design.|Tôi giỏi dàn trang."),
  "interview|phỏng vấn\nstrength|điểm mạnh\nweakness|điểm yếu\napply|ứng tuyển\nposition|vị trí\nexperience|kinh nghiệm\nportfolio|hồ sơ tác phẩm\nqualification|bằng cấp\nresponsible for|chịu trách nhiệm\nhire|tuyển dụng\nteamwork|làm việc nhóm\nsalary|lương",
  "Trả lời 5 câu phỏng vấn phổ biến với AI.", "Viết đoạn trả lời Tell me about yourself."),
W(3, "Thuyết trình ngắn", "Ngắt nghỉ và nhấn ý chính khi thuyết trình",
  G("Từ nối logic", "however, because, so, although, for example, in addition.", "The design is simple. However, it's very effective.|Thiết kế đơn giản. Tuy nhiên, rất hiệu quả."),
  G("Cấu trúc bài nói", "Today I'm going to talk about… First… Next… To sum up…", "To sum up, color is important.|Tóm lại, màu sắc rất quan trọng."),
  "presentation|bài thuyết trình\nslide|trang chiếu\naudience|khán giả\nintroduce|giới thiệu\nmain point|ý chính\nexample|ví dụ\nsummary|tóm tắt\nconclusion|kết luận\nquestion|câu hỏi\nhowever|tuy nhiên\nalthough|mặc dù\nin addition|ngoài ra",
  "Thuyết trình 2 phút về một sản phẩm bạn làm.", "Viết dàn ý 3 phần cho bài thuyết trình."),
W(3, "Ôn tập giai đoạn 3", "Shadowing 1 đoạn podcast 1 phút, ghi âm so sánh",
  G("Ôn các thì hoàn thành, so sánh, câu điều kiện", "Làm lại các câu ví dụ của tuần 18–34.", "If I had started earlier, …|(Xem trước loại 3 cho vui)"),
  G("Ôn bị động, mệnh đề quan hệ, câu gián tiếp", "Tự đặt 2 câu cho mỗi điểm.", "The logo which was designed by Mai is the best.|Logo do Mai thiết kế là đẹp nhất."),
  "review|ôn tập\nmistake|lỗi sai\ncorrect|sửa, đúng\nfluent|trôi chảy\naccent|giọng\nvocabulary|từ vựng\ngrammar|ngữ pháp\npronunciation|phát âm\nlistening|nghe\nspeaking|nói\nconfidence|sự tự tin\nmotivation|động lực",
  "Nói chuyện tự do 5 phút với AI, nhờ sửa lỗi.", "Viết đoạn 150 từ: tiếng Anh của tôi sau 8 tháng."),
# ---------- Giai đoạn 4 ----------
W(4, "Thiết kế đồ họa cơ bản", "Từ chuyên ngành: graphic /ˈɡræfɪk/, visual /ˈvɪʒuəl/",
  G("Mô tả thiết kế bằng tính từ", "clean, bold, minimal, balanced, eye-catching.", "The poster looks clean and bold.|Poster trông gọn và mạnh."),
  G("Câu đề xuất: I suggest + V-ing / we could…", "Đưa ý kiến chỉnh sửa lịch sự.", "I suggest using more white space.|Tôi đề xuất dùng nhiều khoảng trắng hơn."),
  "visual|hình ảnh, thị giác\nelement|yếu tố\nshape|hình khối\nline|đường nét\ntexture|chất liệu bề mặt\ncontrast|tương phản\nbalance|cân bằng\nalignment|căn lề\nhierarchy|thứ bậc thị giác\nwhite space|khoảng trắng\nmockup|bản dựng mẫu\nconcept|ý tưởng chủ đạo",
  "Mô tả một poster bạn thích bằng 6 câu.", "Viết bản mô tả concept cho một poster giáo dục."),
W(4, "Typography", "Đọc tên phông: serif, sans-serif, Helvetica",
  G("Danh từ ghép chuyên ngành", "font size, line height, letter spacing.", "Increase the line height a little.|Tăng khoảng cách dòng một chút."),
  G("Câu so sánh trong góp ý chữ", "too + adj / not … enough.", "The title is too small.|Tiêu đề quá nhỏ.", "The text isn't readable enough.|Chữ chưa đủ dễ đọc."),
  "typeface|kiểu chữ\nfont|phông chữ\nserif|chân chữ\nsans-serif|không chân\nweight|độ đậm\nbold|đậm\nitalic|nghiêng\nkerning|khoảng cách cặp chữ\ntracking|khoảng cách chữ\nleading|khoảng cách dòng\nheadline|tiêu đề lớn\nreadability|độ dễ đọc",
  "Giải thích vì sao bạn chọn một phông chữ cho bìa sách.", "Viết 5 câu góp ý typography cho một trang sách."),
W(4, "Màu sắc và bố cục", "Đọc mã màu và số: CMYK, RGB, hex",
  G("Câu mệnh lệnh trong hướng dẫn chỉnh sửa", "Make…, Move…, Change… to…", "Change the background to white.|Đổi nền sang màu trắng."),
  G("Giới từ vị trí trong bố cục", "at the top, in the center, on the left, at the bottom.", "Put the logo at the top right.|Đặt logo ở góc trên bên phải."),
  "palette|bảng màu\nhue|sắc độ\nsaturation|độ bão hòa\nbrightness|độ sáng\ngradient|chuyển màu\ngrid|lưới\nmargin|lề\ncolumn|cột\nspacing|khoảng cách\ncomposition|bố cục\nfocal point|điểm nhấn\nbleed|phần tràn lề",
  "Hướng dẫn đồng nghiệp chỉnh một banner bằng 6 câu mệnh lệnh.", "Viết brief màu sắc cho một bộ nhận diện."),
W(4, "Thiết kế sách và dàn trang", "Đọc thuật ngữ InDesign: master page, paragraph style",
  G("Bị động trong quy trình dàn trang", "The text is placed… The styles are applied…", "Paragraph styles are applied automatically.|Kiểu đoạn được áp dụng tự động."),
  G("Câu điều kiện trong quy tắc", "If the heading is long, reduce the size.", "If an image is low resolution, replace it.|Nếu ảnh độ phân giải thấp, hãy thay ảnh."),
  "page|trang\nspread|trang đôi\nmaster page|trang mẫu\nparagraph style|kiểu đoạn\ncharacter style|kiểu ký tự\ntext frame|khung chữ\noverset text|chữ tràn khung\nfootnote|chú thích cuối trang\ntable of contents|mục lục\nexport|xuất file\nimposition|bình trang\npreflight|kiểm tra trước in",
  "Giải thích quy trình dàn trang một cuốn sách giáo dục.", "Viết checklist 8 bước kiểm tra file trước khi in."),
W(4, "Phần mềm Adobe", "Đọc tên công cụ: Pen Tool, Layer, Mask",
  G("Hướng dẫn thao tác: Go to… > Select… > Click…", "Đọc và viết hướng dẫn từng bước.", "Go to File > Export and select PDF.|Vào File > Export rồi chọn PDF."),
  G("Câu hỏi khi gặp lỗi", "Why does…? How can I…? What happens if…?", "How can I fix missing fonts?|Làm sao để sửa lỗi thiếu phông?"),
  "tool|công cụ\nlayer|lớp\nmask|mặt nạ\nselect|chọn\ncrop|cắt ảnh\nresize|đổi kích thước\nresolution|độ phân giải\nshortcut|phím tắt\nworkspace|không gian làm việc\npanel|bảng điều khiển\nundo|hoàn tác\nsave as|lưu thành",
  "Xem 1 tutorial Photoshop tiếng Anh, tóm tắt lại bằng lời.", "Viết hướng dẫn 6 bước xuất file PDF in ấn."),
W(4, "Brief và phản hồi khách hàng", "Ngữ điệu lịch sự khi góp ý",
  G("Góp ý lịch sự", "Could we…? It might be better to… What do you think about…?", "It might be better to use a lighter color.|Có lẽ nên dùng màu sáng hơn."),
  G("Xác nhận và làm rõ yêu cầu", "Just to confirm, … / Do you mean…?", "Just to confirm, you want three options?|Xin xác nhận lại, anh muốn ba phương án?"),
  "brief|bản yêu cầu\nrequirement|yêu cầu\nrevision|bản sửa\nround|vòng chỉnh sửa\noption|phương án\napprove|duyệt\nreject|từ chối\nclarify|làm rõ\nexpectation|kỳ vọng\nbudget|ngân sách\ntimeline|tiến độ\nscope|phạm vi công việc",
  "Đóng vai trao đổi brief với khách hàng nước ngoài.", "Viết email phản hồi khách sau vòng sửa thứ hai."),
W(4, "Marketing cơ bản", "Từ marketing: campaign /kæmˈpeɪn/, audience",
  G("Mục đích với to V / in order to", "Nói lý do làm gì.", "We post daily to grow our audience.|Chúng tôi đăng mỗi ngày để tăng lượng khán giả."),
  G("Số liệu: increase by / decrease to", "Mô tả thay đổi số liệu.", "Sales increased by 20%.|Doanh số tăng 20%."),
  "marketing|tiếp thị\ncampaign|chiến dịch\ntarget audience|khách hàng mục tiêu\ncustomer|khách hàng\nproduct|sản phẩm\nconversion|chuyển đổi\nlead|khách tiềm năng\nfunnel|phễu bán hàng\nads|quảng cáo\nreach|lượt tiếp cận\nengagement|tương tác\nstrategy|chiến lược",
  "Trình bày ý tưởng một chiến dịch cho khóa học online.", "Viết 5 câu mô tả khách hàng mục tiêu của một khóa học."),
W(4, "Thương hiệu", "Đọc slogan có nhịp điệu",
  G("Hiện tại đơn để nói giá trị thương hiệu", "The brand stands for… / We believe…", "Our brand stands for clarity.|Thương hiệu của chúng tôi đại diện cho sự rõ ràng."),
  G("Tính từ mô tả cá tính thương hiệu", "friendly, trustworthy, playful, premium.", "The tone should be warm and friendly.|Giọng điệu nên ấm áp và thân thiện."),
  "brand|thương hiệu\nidentity|nhận diện\nlogo|biểu tượng\nslogan|khẩu hiệu\nvalue|giá trị\nmission|sứ mệnh\nvision|tầm nhìn\ntone of voice|giọng điệu\nguideline|cẩm nang hướng dẫn\nconsistent|nhất quán\npremium|cao cấp\ntrustworthy|đáng tin",
  "Giới thiệu thương hiệu bạn đang làm bằng 1 phút.", "Viết brand story 100 từ."),
W(4, "Mạng xã hội và nội dung", "Đọc caption ngắn, tự nhiên",
  G("Viết caption: câu ngắn, mệnh lệnh, câu hỏi", "Kêu gọi hành động (CTA).", "Save this post for later!|Lưu bài này để xem sau!"),
  G("Câu hỏi tương tác", "Which one do you prefer? What's your favorite…?", "Which cover do you like, A or B?|Bạn thích bìa nào, A hay B?"),
  "content|nội dung\ncaption|chú thích bài đăng\nhashtag|thẻ hashtag\nreel|video ngắn\nstory|tin\nviral|lan truyền\ntrend|xu hướng\ncall to action|lời kêu gọi hành động\nschedule|lên lịch\ninsight|chỉ số, thấu hiểu\ncomment|bình luận\naudience|người xem",
  "Nói về một bài đăng bạn thấy hiệu quả và vì sao.", "Viết 3 caption tiếng Anh cho bài đăng khóa học."),
W(4, "AI và prompt", "Đọc từ AI: model, prompt, generate",
  G("Câu mệnh lệnh rõ ràng cho AI", "Create… / Write… / Use… / Avoid…", "Write a short summary in Vietnamese.|Viết một đoạn tóm tắt ngắn bằng tiếng Việt."),
  G("Ràng buộc: must, should, don't", "Đặt quy tắc trong prompt.", "The image must have a white background.|Ảnh phải có nền trắng."),
  "artificial intelligence|trí tuệ nhân tạo\nprompt|câu lệnh\nmodel|mô hình\ngenerate|tạo ra\noutput|kết quả đầu ra\ninput|đầu vào\ncontext|ngữ cảnh\ninstruction|chỉ dẫn\nexample|ví dụ mẫu\nformat|định dạng\nlimit|giới hạn\nautomate|tự động hóa",
  "Giải thích cho đồng nghiệp cách bạn dùng AI trong công việc.", "Viết 3 prompt tiếng Anh cho công việc thiết kế."),
W(4, "Prompt tạo ảnh AI", "Đọc từ mô tả phong cách: illustration, flat, watercolor",
  G("Mô tả ảnh: chủ thể + hành động + bối cảnh + phong cách", "Cấu trúc prompt ảnh.", "A Vietnamese student reading a book, flat 2D illustration, soft colors.|Một học sinh Việt Nam đọc sách, minh họa 2D phẳng, màu dịu."),
  G("Từ phủ định trong prompt", "no text, without shadows, avoid…", "No text, plain white background.|Không có chữ, nền trắng trơn."),
  "illustration|minh họa\nflat|phẳng\nrealistic|tả thực\nwatercolor|màu nước\nlighting|ánh sáng\nbackground|nền\nforeground|tiền cảnh\nstyle|phong cách\naspect ratio|tỉ lệ khung hình\ncharacter|nhân vật\nscene|cảnh\nclean lines|nét sạch",
  "Đọc to và giải thích 3 prompt ảnh bạn từng dùng.", "Viết 5 prompt ảnh minh họa sách giáo dục bằng tiếng Anh."),
W(4, "Lập trình và tự động hóa", "Đọc ký hiệu: bracket, colon, slash, underscore",
  G("Câu điều kiện trong logic code", "If… then… else…", "If the file exists, open it. Otherwise, create it.|Nếu file tồn tại thì mở, nếu không thì tạo mới."),
  G("Mô tả chức năng: This script + V-s", "Hiện tại đơn mô tả tác dụng.", "This script exports all pages to PDF.|Script này xuất mọi trang ra PDF."),
  "script|kịch bản lệnh\ncode|mã\nfunction|hàm\nvariable|biến\nloop|vòng lặp\nerror|lỗi\nbug|lỗi phần mềm\nrun|chạy\nfile|tệp\nfolder|thư mục\ndata|dữ liệu\ntemplate|mẫu",
  "Giải thích bằng tiếng Anh quy trình Word → JSON → InDesign.", "Viết comment tiếng Anh cho 5 dòng code mẫu."),
W(4, "Đọc tài liệu kỹ thuật", "Đọc lướt (skimming) và tìm ý (scanning)",
  G("Bị động và mệnh lệnh trong tài liệu", "Tài liệu kỹ thuật hay dùng: is required, can be used, Note that…", "An API key is required.|Cần có khóa API."),
  G("Từ chỉ điều kiện: unless, otherwise, by default", "Hiểu các chú thích quan trọng.", "By default, the file is saved as PDF.|Mặc định file được lưu dạng PDF."),
  "documentation|tài liệu\nguide|hướng dẫn\nrequired|bắt buộc\noptional|tùy chọn\ndefault|mặc định\nparameter|tham số\nsupport|hỗ trợ\nversion|phiên bản\ninstall|cài đặt\nfeature|tính năng\nnote|lưu ý\nexample|ví dụ",
  "Đọc 1 trang tài liệu Adobe/Claude và tóm tắt lại bằng lời.", "Ghi chú 10 thuật ngữ mới từ tài liệu bạn đọc."),
W(4, "Email công việc", "Đọc email to, rõ, đúng ngữ điệu",
  G("Mở và kết email", "I hope you're well. / Please find attached… / Best regards.", "Please find attached the final files.|Gửi kèm các file cuối cùng."),
  G("Yêu cầu lịch sự", "Could you please…? I would appreciate it if…", "Could you please send the text by Monday?|Anh vui lòng gửi văn bản trước thứ Hai được không?"),
  "attached|đính kèm\nregarding|về việc\nfollow up|theo dõi, nhắc lại\nreminder|lời nhắc\nappreciate|cảm kích\nasap|càng sớm càng tốt\ninvoice|hóa đơn\nquote|báo giá\nfeedback|phản hồi\nupdate|cập nhật\nissue|vấn đề\nresolve|giải quyết",
  "Đọc to 2 email mẫu và ghi âm.", "Viết 2 email: gửi báo giá và nhắc hạn phản hồi."),
W(4, "Thuyết trình portfolio", "Luyện giọng tự tin, tốc độ vừa phải",
  G("Kể dự án theo STAR", "Situation, Task, Action, Result.", "The client needed a new series of book covers.|Khách cần một bộ bìa sách mới."),
  G("Nói kết quả bằng số liệu", "It helped increase… / We reduced… by…", "The new layout reduced production time by 30%.|Bố cục mới giảm 30% thời gian sản xuất."),
  "portfolio|hồ sơ tác phẩm\ncase study|nghiên cứu điển hình\nchallenge|thách thức\nsolution|giải pháp\noutcome|kết quả\nimpact|tác động\nrole|vai trò\ncollaborate|cộng tác\nlaunch|ra mắt\nfeedback|phản hồi\nimprove|cải thiện\nachievement|thành tựu",
  "Thuyết trình 3 phút về dự án tâm đắc nhất.", "Viết case study 150 từ theo STAR."),
W(4, "Họp và trao đổi", "Ngắt lời lịch sự và đưa ý kiến",
  G("Đưa ý kiến và đồng ý / phản đối", "In my opinion… / I agree. / I see your point, but…", "I see your point, but the deadline is tight.|Tôi hiểu ý anh, nhưng hạn khá gấp."),
  G("Thương lượng", "What if we…? Would you accept…?", "What if we reduce the number of pages?|Nếu mình giảm số trang thì sao?"),
  "agenda|chương trình họp\nopinion|ý kiến\nagree|đồng ý\ndisagree|không đồng ý\nsuggest|đề xuất\nnegotiate|thương lượng\ncompromise|thỏa hiệp\ndeadline|hạn chót\npriority|ưu tiên\naction item|việc cần làm\nminutes|biên bản họp\nfollow-up|việc tiếp theo",
  "Đóng vai họp với AI để thương lượng deadline.", "Viết biên bản họp 5 dòng bằng tiếng Anh."),
W(4, "Tổng kết 12 tháng", "Ghi âm bài tự giới thiệu, so sánh với bản tuần 8",
  G("Ôn toàn bộ các thì", "Tự kể hành trình 12 tháng với đủ các thì.", "A year ago I couldn't speak English. Now I can talk about my work.|Một năm trước tôi không nói được tiếng Anh. Giờ tôi nói được về công việc."),
  G("Đặt mục tiêu năm tiếp theo", "I'm going to… / I will… / My goal is to…", "My goal is to read technical docs without a dictionary.|Mục tiêu của tôi là đọc tài liệu kỹ thuật không cần từ điển."),
  "journey|hành trình\nreflect|nhìn lại\nmilestone|cột mốc\nhabit|thói quen\ndiscipline|kỷ luật\nconsistent|đều đặn\nachieve|đạt được\nimprovement|sự tiến bộ\nnext step|bước tiếp theo\nlevel|trình độ\nchallenge|thử thách\ncelebrate|ăn mừng",
  "Nói 5 phút về hành trình học tiếng Anh 1 năm qua.", "Viết bài 200 từ tổng kết năm học và mục tiêu năm sau."),
]

assert len(WEEKS) == 52, len(WEEKS)
