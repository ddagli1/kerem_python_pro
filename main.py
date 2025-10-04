from flask import Flask, render_template, request

app = Flask(__name__)

# Ana sayfa (index)
@app.route("/")
def index():
    return render_template("index.html")

# Quiz sayfası
@app.route("/quiz")
def quiz():
    return render_template("quiz.html")

# Quiz sonuçlarını işleyen ve görüntüleyen route
@app.route("/submit-quiz", methods=["POST"])
def quiz_result():
    if request.method == "POST":
        # Formdan gelen verileri al
        q1_answer = request.form.get('q1')
        q2_answer = request.form.get('q2')
        q3_answer = request.form.get('q3')
        q4_answer = request.form.get('q4')
        q5_answer = request.form.get('q5')

        # Cevapları işleyebiliriz (örneğin, doğru cevaplarla karşılaştırma yapabiliriz)
        # Bu kısmı ihtiyacınıza göre özelleştirebilirsiniz.
        
        correct_answers = {
            'q1': 'b',  # Doğru cevap: "Fabrikalarda fosil yakıt kullanmak"
            'q2': 'a',  # Doğru cevap: "Güneş enerjisi"
            'q3': 'c',  # Doğru cevap: "Kuraklık ve sıcak hava dalgaları"
            'q4': 'b',  # Doğru cevap: "Yenilenebilir enerji kullanmak"
            'q5': 'c'   # Doğru cevap: "Yükselir"
        }

        score = 0

        # Kullanıcının verdiği cevapları kontrol et
        for question, correct_answer in correct_answers.items():
            user_answer = locals().get(f"{question}_answer")
            if user_answer == correct_answer:
                score += 1

        # Sonuçları "quiz_result.html" sayfasında görüntüleyelim
        return render_template("quiz_result.html", score=score)

# Uygulamayı başlat
if __name__ == "__main__":
    app.run(debug=True, port=8080)
