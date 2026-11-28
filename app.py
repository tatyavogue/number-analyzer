from flask import Flask, render_template, request, session, redirect, url_for
import os
app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY")

@app.route("/", methods=["GET", "POST"])
def home():
    total = None
    difference = None
    multiplication = None
    division = None
    comparison = None
    parity1 = None
    parity2 = None
    error = None
    language = session.get("language", "en" )


    if request.method == "POST":
        print(request.form)
        if request.form.get("action") == "change_language":
            new_language = request.form.get("language")
            session["language"] = new_language
            return redirect(url_for("home"))
        elif request.form.get("action") == "analyze":

            try:
                num1 = float(request.form["num1"])
                num2 = float(request.form["num2"])

                total = num1 + num2
                difference = num1 - num2
                multiplication = num1 * num2

                if num2 == 0:
                    if language == "en":
                        division = "You can’t divide by zero"
                    else:
                        division = "На ноль делить нельзя"
                else:
                    division = num1 / num2 

                if num1 > num2:
                    if language == "en":
                        comparison = f"{num1} is greater than {num2}"
                    else:
                        comparison = f"{num1} больше {num2}"
                elif num2 > num1:
                    if language == "en":
                        comparison = f"{num2} is greater than {num1}"
                    else:
                        comparison = f"{num2} больше {num1}"
                else:
                    if language == "en":
                        comparison = "The numbers are equal."
                    else:
                        comparison = "Числа равны"

                if num1 % 2 == 0:
                    if language == "en":
                        parity1 = f"{num1} - even number"
                    else:
                        parity1 = f"{num1} - чётное число"
                else:
                    if language == "en":
                        parity1 = f"{num1} - odd number"
                    else:
                        parity1 = f"{num1} - нечётное число"

                if num2 % 2 == 0:
                    if language == "en":
                        parity2 = f"{num2} - even number"
                    else:
                        parity2 = f"{num2} - чётное число"
                else:
                    if language == "en":
                        parity2 = f"{num2} - odd number"
                    else:
                        parity2 = f"{num2} - нечётное число"

            except ValueError:
                error = "Please enter the valid numbers"

    return render_template("index.html", total=total, difference=difference, multiplication=multiplication, division=division, comparison=comparison, parity1=parity1, parity2=parity2, error=error, language=language)

if __name__== "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")