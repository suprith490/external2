from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/reg', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        return render_template('success.html')
    return render_template('reg.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0')
