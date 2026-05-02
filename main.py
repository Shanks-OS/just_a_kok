

# -*- coding: utf-8 -*-
from flask import Flask, session, request, redirect, url_for, render_template
import os
import db_scripts as db
import random


# def index1():
#     return '''
#     <html>
#         <head>
#             <title>Регистрация</title>
#         </head>
#         <body>
#             <h1>Регистрация</h1>
#             <p><h2>Заполните анкету:</h2>
#             <p><b>Ваше имя:</b> <input type="text" name="name1"> </p>     
#             <p><b>Ваша фамилия:</b> <input type="text" name="name2"></p>     
#             <p><b>Ваш возраст:</b> <input type="number" name="number" value="10" min="10" max="18" step="1"> </p> 
#         </body>
#     </html>'''
def index():
    quizes = db.show('quiz')
    quizs = []
    for quiz_item in quizes:
        quiz_id = quiz_item[0]
        quiz_name = quiz_item[1]
        quizs.append((quiz_id, quiz_name))
    
    return render_template('index.html', quizs = quizs)
    # html = '''
    # <html>
    # <head>
    #     <title>Выбор викторины</title>
    #     <style>
    #         body { font-family: Arial; margin: 50px; text-align: center; }
    #         .quiz-btn { 
    #             display: block; margin: 10px auto; padding: 15px 30px; 
    #             font-size: 18px; background-color: #4CAF50; color: white;
    #             border: none; cursor: pointer; text-decoration: none; width: 300px;
    #         }
    #     </style>
    # </head>
    # <body>
    #     <h1>Выберите викторину:</h1>
    # '''
    # 
    #     html += f'<a href="/test?quiz_id={quiz_id}" class="quiz-btn">{quiz_name}</a>'
    
    # html += '</body></html>'
    # return html
folder = os.getcwd()
def test():
    if request.method == 'GET':
        quiz_id = request.args.get('quiz_id')
        session['quiz_id'] = quiz_id
        session['last_question_id'] = 0
        session['score'] = 0
        session['total'] = 0
        
        question_data = db.get_question_after(0, quiz_id)
    else:
        quiz_id = session.get('quiz_id')
        last_id = session.get('last_question_id')
        
        user_answer = request.form.get('answer')
        correct_answer = request.form.get('correct')
        
        if user_answer == correct_answer:
            session['score'] += 1
        
        session['total'] += 1
        question_data = db.get_question_after(last_id, quiz_id)

    if question_data:
        q_id, q_text, ans, w1, w2, w3 = question_data
        session['last_question_id'] = q_id
        
        options = [ans, w1, w2, w3]
        random.shuffle(options)
        
        options_html = "".join([f'<button name="answer" value="{opt}" class="btn">{opt}</button>' for opt in options])
        
        return f'''
        <html>
        <head><style>
            body {{ font-family: Arial; text-align: center; padding: 50px; }}
            .btn {{ display: block; margin: 10px auto; padding: 10px; width: 250px; cursor: pointer; }}
        </style></head>
        <body>
            <p>Вопрос №{session['total'] + 1}</p>
            <h1>{q_text}</h1>
            <form method="post" action="/test">
                <input type="hidden" name="correct" value="{ans}">
                {options_html}
            </form>
        </body>
        </html>
        '''
    else:
        return redirect(url_for('result'))
db.add_links()



def result():
    score = session.get('score', 0)
    total = session.get('total', 0)
    return render_template('result.html', score1 = score, total1 = total)
    
app = Flask(__name__, template_folder=folder, static_folder=folder)
app.config['SECRET_KEY'] = 'VeryStrongKey'
# app.add_url_rule('/', 'index1', index1)
app.add_url_rule('/quiz_pick', 'index', index)
app.add_url_rule('/test', 'test', test, methods=['GET', 'POST'])
app.add_url_rule('/result', 'result', result)

if __name__ == "__main__":
    
    app.run(host=('0.0.0.0'))




