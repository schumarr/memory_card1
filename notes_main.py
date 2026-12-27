from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QHBoxLayout, QLabel, QButtonGroup, QVBoxLayout, QMessageBox, QRadioButton, QGroupBox
from random import shuffle, randint
app = QApplication([])
window = QWidget()
window.setWindowTitle('Memory Card')
window.resize(400,300)
class Question():
    def __init__(self,question, right_answer,wrong1,wrong2,wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3

question = QLabel('Какой национальности не существует?')
answer = QPushButton('Ответить')

radio_answer = QGroupBox('Варианты ответов')
rb1 = QRadioButton('Энцы')
rb2 = QRadioButton('Чулымцы')
rb3 = QRadioButton('Смурфы')
rb4 = QRadioButton('Алеуты')

layout_ans1 = QHBoxLayout()
layout_ans2 = QVBoxLayout()
layout_ans3 = QVBoxLayout()

layout_ans2.addWidget(rb1)
layout_ans2.addWidget(rb3)
layout_ans3.addWidget(rb2)
layout_ans3.addWidget(rb4)
layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3)
radio_answer.setLayout(layout_ans1)
main_layout = QVBoxLayout()
main_layout.addWidget(question)
main_layout.addWidget(radio_answer)
main_layout.addWidget(answer)

AnsGroupBox = QGroupBox('Результат теста')
trueResult = QLabel ('Правильно/Неправильно')
trueCorrect = QLabel('Правильный ответ')
trueResult.setAlignment(Qt.AlignCenter)
trueCorrect.setAlignment(Qt.AlignCenter)

layout_res = QVBoxLayout()
layout_res.addWidget(trueResult)
layout_res.addWidget(trueCorrect)
AnsGroupBox.setLayout(layout_res)

main_layout.addWidget(AnsGroupBox)

RadioGroup = QButtonGroup()
RadioGroup.addButton(rb1)
RadioGroup.addButton(rb2)
RadioGroup.addButton(rb3)
RadioGroup.addButton(rb4)
AnsGroupBox.hide()
answers = [rb1,rb2,rb3,rb4]

def show_correct(res):
    trueResult.setText(res)
    show_result()

def show_result():
    radio_answer.hide()
    AnsGroupBox.show()
    answer.setText('Следующий вопрос')
def show_question():
    radio_answer.show()
    AnsGroupBox.hide()
    answer.setText('Ответить')
    RadioGroup.setExclusive(False)
    rb1.setChecked(False)
    rb2.setChecked(False)
    rb3.setChecked(False)
    rb4.setChecked(False)
    RadioGroup.setExclusive(True)

question_list = []
q1 = Question(
    'Государственный язык Португалии',
    'Португальский',
    'Английский', 'Испанский', 'Бразильский'
)
question_list.append(q1)
q2 = Question(
    'Какого цвета нет на флаге России?',
    'Зеленый',
    'Синий', 'Красный', 'Белый'
)
question_list.append(q2)
q3 = Question(
    'Что из этого не является ягодой?',
    'Банан',
    'Голубика', 'Малина', 'Крыжовник'
)
question_list.append(q3)

    
def ask(q: Question):
    shuffle(answers)
    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    question.setText(q.question)
    trueCorrect.setText(q.right_answer)
    show_question()



def check_answer():
    if answers[0].isChecked():
        window.score += 1
        show_correct('Правильно!')
    else:
        show_correct('Неверно!')
    print('Статистика')
    print('-Всего вопросов:', window.total)
    print('-Правильных ответов:', window.score)
    rating = window.score / window.total * 100
    print('Рейтинг:', rating, '%')
def next_question():
    window.total += 1
    window.cur_question = randint(0, len(question_list) - 1)
    q = question_list[window.cur_question]
    ask(q)
def click_ok():
    if answer.text() == 'Ответить':
        check_answer()
    else:
        next_question()


window.cur_question = -1
window.total = 0
window.score = 0

answer.clicked.connect(click_ok)
window.setLayout(main_layout)
next_question()
window.show()
app.exec_()
#готово
