from flask import Flask, render_template, request, session, redirect, url_for
import random
import namematch as nm

app = Flask(__name__)
app.secret_key = 'secret'

USERS = {
    'jihyuny09':'1234'
}

LUCK = [
    '좋은하루보내세요',
    '운이좋다.',
    '야르한운세네요',
    '조심스러운 하루 보내세요',
    '뭘하든 잘될 날이에요',
    '불안한 날이에요',
    '평범해요'
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')
    username = request.form.get('username')
    password = request.form.get('password')
    if username in USERS and password == USERS[username]:
        session['username'] = username
        return redirect(url_for('index'))
    else:
        return render_template('login.html', error='잘못된 아이디 또는 비밀번호')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

@app.route('/namematch')
def namematch():
    return render_template('namematch.html')

@app.route('/nmresult', methods=['POST'])
def nmresult():
    name1 = request.form.get('name1')
    name2 = request.form.get('name2')
    seq = nm.make_sequence(name1, name2)
    score = nm.compatibility_score(seq)
    return render_template('nmresult.html', score=score, name1=name1, name2=name2) 

@app.route('/luck', methods=['GET','POST'])
def luck():
    flag = request.form.get('flag')
    if flag:
        text = random.choice(LUCK)
        return render_template('luck.html', text=text)

    return render_template('luck.html')


if __name__ == "__main__":
    app.run(host='0.0.0.0', debug=True, port=5001)