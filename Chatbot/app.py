from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "secret"

# ---------------- USER DATA ---------------- #
USER_DATA = {
    "username": "shreya",
    "password": "1234",
    "balance": 50000
}

# ---------------- BANK QUESTIONS ---------------- #
qa = {

"what is a bank":"A bank is a financial institution that accepts deposits and provides loans.",
"bank services":"We provide accounts, loans, cards and digital banking services.",
"working hours":"Bank working hours are 10 AM to 4 PM (Mon-Fri).",
"bank location":"We have branches across India.",
"customer care":"Call 1800-123-456.",
"ifsc code":"IFSC code is printed on your cheque book.",
"swift code":"Contact branch for SWIFT code details.",
"bank holidays":"Check official website for holidays.",
"update details":"Visit branch with ID proof.",
"branch finder":"Use branch locator on website.",

"savings account":"Savings account helps you save money safely.",
"minimum balance":"Minimum balance required is ₹1000.",
"open savings account":"Aadhaar and PAN required.",
"savings interest rate":"Interest rate is 4% per year.",
"zero balance":"Zero balance account available.",
"check balance":"Use ATM or mobile banking.",
"download statement":"Download from internet banking.",
"close savings account":"Submit closure form at branch.",
"joint account":"Joint account facility available.",
"add nominee":"Nominee can be added at branch.",

"loan types":"Home, car, personal, education loans available.",
"home loan":"Home loan up to ₹50 lakhs.",
"car loan":"Car loan with flexible EMI.",
"personal loan":"Personal loan up to ₹10 lakhs.",
"education loan":"Education loan for students.",

"apply credit card":"Apply online or at branch.",
"credit limit":"Depends on income.",
"block debit card":"Call customer care immediately.",
"change atm pin":"Change PIN at ATM.",

"internet banking":"Register online.",
"mobile banking":"Download and register.",
"what is upi":"UPI is instant payment system.",

"otp":"Never share OTP.",
"kyc":"Complete KYC for services.",
"customer support":"24/7 customer support available."
}

chat_history = []

# ---------------- LOGIN ---------------- #
@app.route("/", methods=["GET","POST"])
def login():

    error = ""

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == USER_DATA["username"] and password == USER_DATA["password"]:
            session["user"] = username
            return redirect("/chat")
        else:
            error = "Invalid Login"

    return render_template("login.html", error=error)


# ---------------- CHATBOT PAGE ---------------- #
@app.route("/chat", methods=["GET","POST"])
def chat():

    if "user" not in session:
        return redirect("/")

    response = ""

    if request.method == "POST":

        user_input = request.form["message"].lower()

        response = "Please ask banking related question."

        for question in qa:
            if question in user_input:
                response = qa[question]
                break

        chat_history.append(("You", user_input))
        chat_history.append(("Bot", response))

    return render_template(
        "index.html",
        chat_history=chat_history,
        balance=USER_DATA["balance"]
    )


# ---------------- BALANCE ---------------- #
@app.route("/balance")
def balance():

    chat_history.append(("Bot", f"Your balance is ₹{USER_DATA['balance']}"))
    return redirect("/chat")


# ---------------- DEPOSIT ---------------- #
@app.route("/deposit", methods=["POST"])
def deposit():

    amount = int(request.form["amount"])

    USER_DATA["balance"] += amount

    chat_history.append(("Bot", f"₹{amount} Deposited Successfully"))

    return redirect("/chat")


# ---------------- WITHDRAW ---------------- #
@app.route("/withdraw", methods=["POST"])
def withdraw():

    amount = int(request.form["amount"])

    if USER_DATA["balance"] >= amount:
        USER_DATA["balance"] -= amount
        chat_history.append(("Bot", f"₹{amount} Withdrawn Successfully"))
    else:
        chat_history.append(("Bot", "Insufficient Balance"))

    return redirect("/chat")

if __name__ == "__main__":
    app.run(debug=True)