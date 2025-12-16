from flask import Flask, render_template, request, redirect, url_for, session
import random

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # 用於加密會話資料

all_questions = [
    {
        "question": "海綿寶寶的朋友是誰?",
        "options": ["A.派小星", "B.薯星星", "C.大猩猩", "D.派大星"],
        "answer": "D.派大星"
    },
    {
        "question": "劉禪的爹是誰?",
        "options": ["A.劉鼻水", "B.劉備", "C.劉謙", "D.劉德華"],
        "answer": "B.劉備"
    },
    {
        "question": "海馬瀨人擁有三張的稀有卡是?",
        "options": ["A.青眼黑龍", "B.紅眼黑龍", "C.青眼白龍", "D.紅眼白龍"],
        "answer": "C.青眼白龍"
    },
    {
        "question": "電機系辦在系館幾樓?",
        "options": ["A.1樓", "B.3樓", "C.2樓", "D.4樓"],
        "answer": "C.2樓"
    },
    {
        "question": "中央大學操場一圈長度?",
        "options": ["A.200m", "B.400cm", "C.600m", "D.400m"],
        "answer": "D.400m"
    },
    {
        "question": "哆啦A夢是?",
        "options": ["A.狸貓", "B.狐狸", "C.機器貓", "D.機器狸貓"],
        "answer": "C.機器貓"
    },
    {
        "question": "2020東京奧運台灣羽球選手戴資穎最終成績是?",
        "options": ["A.金牌", "B.銀牌", "C.銅牌", "D.第四名"],
        "answer": "B.銀牌"
    },
    {
        "question": "海賊王魯夫吃下什麼後能伸縮自如?",
        "options": ["A.香蕉果實", "B.草莓果實", "C.天使果實", "D.橡膠果實"],
        "answer": "D.橡膠果實"
    },
    {
        "question": "諸葛亮字是?",
        "options": ["A.孔丘", "B.孔明", "C.孔劉", "D.孔方兄"],
        "answer": "B.孔明"
    },
    {
        "question": "中央大學在哪條路上?",
        "options": ["A.中央路", "B.中山路", "C.中正路", "D.中大路"],
        "answer": "D.中大路"
    },
    {
        "question": "哈利波特中，每年黑魔法防禦術教授都會更換，以下何者未曾擔任過此職位?",
        "options": ["A.石內卜", "B.吉德羅洛哈", "C.麥米奈娃", "D.雷木斯路平"],
        "answer": "C.麥米奈娃"
    },
    {
        "question": "中央大學在台時期有過幾位校長?",
        "options": ["A.8", "B.10", "C.12", "D.14"],
        "answer": "B.10"
    },
    {
        "question": "哈利波特中，佛地魔王的原名是?",
        "options": ["A.西追迪歌里", "B.雷木斯路平", "C.維喀多克浪", "D.湯姆瑞斗"],
        "answer": "D.湯姆瑞斗"
    },
    {
        "question": "漩渦鳴人的妻子是?",
        "options": ["A.春野櫻", "B.宇志波佐助", "C.旗木卡卡西", "D.日向雛田"],
        "answer": "D.日向雛田"
    },
    {
        "question": "漫威電影中誰沒有舉起雷神之鎚過?",
        "options": ["A.雷神", "B.美國隊長", "C.幻視", "D.綠巨人"],
        "answer": "D.綠巨人"
    },
    {
        "question": "何者不為光合作用產物?",
        "options": ["A.氧氣", "B.葡萄糖", "C.二氧化碳", "D.水"],
        "answer": "C.二氧化碳"
    },
    {
        "question": "誰的頭像未刻在現在的十元硬幣上?",
        "options": ["A.蔣渭水", "B.蔣中正", "C.林獻堂", "D.孫逸仙"],
        "answer": "C.林獻堂"
    },
    {
        "question": "花蓮西邊連接面積最大的縣市是?",
        "options": ["A.台中市", "B.高雄市", "C.台東縣", "D.南投縣"],
        "answer": "D.南投縣"
    },
    {
        "question": "男生跟他老婆的姊姊的老公的關係是?",
        "options": ["A.妯娌", "B.裙帶", "C.表兄弟", "D.連襟"],
        "answer": "D.連襟"
    },
    {
        "question": "以下誰沒當過美國總統?",
        "options": ["A.富蘭克林", "B.柯林頓", "C.希拉蕊", "D.布希"],
        "answer": "C.希拉蕊"
    },
    {
        "question": "哈利波特中，亞瑟衛斯里有幾個小孩?",
        "options": ["A.5", "B.6", "C.7", "D.8"],
        "answer": "C.7"
    },
    {
        "question": "世界上有10種人,下列何者不包含在內?",
        "options": ["A.會二進位的人", "B.會十進位的人", "C.不會二進位的人"],
        "answer": "B.會十進位的人"  # 根據題意，選擇 "會十進位的人" 不在10種人中
    },
    {
        "question": "下列何者不為iphone型號?",
        "options": ["A.iphone9plus", "B.iphone12pro", "C.iphoneXSMAX", "D.iphone7plus"],
        "answer": "A.iphone9plus"
    },
    {
        "question": "中央大學女生宿舍最大編號是?",
        "options": ["A.15", "B.14", "C.13", "D.9"],
        "answer": "B.14"
    },
    {
        "question": "玉山海拔?",
        "options": ["A.3852m", "B.3980m", "C.3417m", "D.3952m"],
        "answer": "D.3952m"
    },
    {
        "question": "誰不是哈利波特的同學?",
        "options": ["A.跩哥。馬份", "B.妙麗。格蘭傑", "C.花兒。戴樂古", "D.榮恩。衛斯理"],
        "answer": "C.花兒。戴樂古"
    },
    {
        "question": "哈利波特中，妙麗。格蘭傑最不擅長的科目是?",
        "options": ["A.占卜學", "B.數位系統導論", "C.計算機概論", "D.天文學"],
        "answer": "A.占卜學"
    },
    {
        "question": "泡麵廣告張君雅的本名是?",
        "options": ["A.張君雅", "B.張鈞甯", "C.簡嘉芸", "D.張紹涵"],
        "answer": "C.簡嘉芸"
    },
    {
        "question": "世界上游最快的魚是?",
        "options": ["A.箭魚", "B.旗魚", "C.金槍魚", "D.藍槍魚"],
        "answer": "B.旗魚"
    },
    {
        "question": "台灣有幾個行政區域(直轄市、縣、市)?",
        "options": ["A.20", "B.21", "C.22", "D.23"],
        "answer": "C.22"
    },
    {
        "question": "姚明身高?",
        "options": ["A.229cm", "B.226cm", "C.226m", "D.231cm"],
        "answer": "A.229cm"
    },
    {
        "question": "台灣面積最大的縣市是?",
        "options": ["A.花蓮縣", "B.高雄市", "C.台東縣", "D.南投縣"],
        "answer": "A.花蓮縣"
    },
    {
        "question": "世界百米紀錄為?",
        "options": ["A.9.71s", "B.9.58s", "C.9.48s", "D.9.69s"],
        "answer": "B.9.58s"
    },
    {
        "question": "中央山脈高度3000m以上的山有幾座?",
        "options": ["A.138", "B.115", "C.123", "D.69"],
        "answer": "A.138"
    },
    {
        "question": "桃園目前人口約為?",
        "options": ["A.229萬", "B.222萬", "C.225萬", "D.227萬"],
        "answer": "A.229萬"
    },
    {
        "question": "眾所周知,哈利波特中,劫盜地圖有4位作者,其中誰是哈利波特的父親?",
        "options": ["A.鹿角", "B.月影", "C.獸足", "D.蟲尾"],
        "answer": "A.鹿角"
    }
]

@app.route('/')
def home():
    return redirect(url_for('rules'))  # 重定向到遊戲規則頁面

@app.route('/rules')
def rules():
    return render_template('rules.html')  # 顯示遊戲規則的模板

@app.route('/start_game')
def start_game():
    session['questions'] = random.sample(all_questions, 20)  # 隨機選擇 20 題
    session['current_question'] = 0  # 將當前題目索引設為 0
    session['score'] = 0  # 初始化得分
    session['user_answers'] = []  # 初始化用戶答案列表
    return render_template('index.html', question=session['questions'][0], question_index=session['current_question'])

@app.route('/submit', methods=['POST'])
def submit():
    if 'questions' not in session:
        return redirect(url_for('home'))

    user_answer = request.form.get('answer')  # 獲取用戶選擇的答案
    correct_answer = session['questions'][session['current_question']]['answer']

    # 儲存用戶答案和正確答案
    session['user_answers'].append({
        'question': session['questions'][session['current_question']]['question'],
        'user_answer': user_answer if user_answer else "未回答",  # 如果沒有選擇，標記為未回答
        'correct_answer': correct_answer,
        'options': session['questions'][session['current_question']]['options']  # 儲存選項內容
    })

    # 判斷用戶選擇的答案
    if user_answer is None:  # 如果沒有選擇答案，視為答錯
        session['score'] += 0  # 可以選擇不加分
    else:
        if user_answer == correct_answer:  # 確保比較時的格式一致
            session['score'] += 5  # 答對加 5 分

    session['current_question'] += 1  # 前往下一題

    if session['current_question'] < len(session['questions']):
        return redirect(url_for('next_question'))
    else:
        return redirect(url_for('result'))
    
@app.route('/next_question')
def next_question():
    current_question = session['current_question']
    # 確保不會嘗試訪問不存在的問題
    if current_question < len(session['questions']):
        question = session['questions'][current_question]
        return render_template('index.html', question=question, question_index=current_question)
    else:
        return redirect(url_for('result'))

@app.route('/result')
def result():
    if 'score' not in session or 'user_answers' not in session:
        return redirect(url_for('home'))  # 如果沒有數據，返回主頁
    
    score = session.get('score', 0)  # 獲取用戶得分，默認為 0
    user_answers = session.get('user_answers', [])  # 獲取用戶答案，默認為空列表
    session.clear()  # 清除會話資料
    
    return render_template('result.html', score=score, user_answers=user_answers)

@app.route('/restart')
def restart():
    session.clear()  # 清除會話資料以開始新的一輪
    return redirect(url_for('home'))  # 重定向到主頁或問題頁面

if __name__ == '__main__':
    app.run(debug=True)
