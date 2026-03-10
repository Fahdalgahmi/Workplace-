from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


def get_operators(team, group):
    if team == "molding":
        if group == "magna":
            return ["Angie", "Fred", "Reggie", "Hassan", "Adhm", "Ronald"]
        elif group == "temp":
            return ["Jerrick"]
        elif group == "breakers":
            return ["Ahmed", "Hamzeh", "Ray", "Abdul"]

    elif team == "coating":
        if group == "magna":
            return ["Mario", "Melinda", "Kaid", "Mesha", "Passean", "Sharecia", "Hanan"]
        elif group == "temp":
            return ["No Temps on coating so far"]

    return ["No data found"]


def get_super_team(choice):
    if choice == "supervisor":
        return "The Supervisor is Mark"
    elif choice == "teamleaders":
        return "Molding Team Leader is Fahd. Coating Team Leader is Monea"
    elif choice == "backups":
        return "The Supervisor backup is Fahd. The Team Leader backup is Hamzeh"
    return "No data found"


def get_tech(option, position=None):
    if option == "molding":
        if position == "em":
            return "The EM is Anthony. Office number 3"
        elif position == "senior":
            return "The Senior Tech is Brandon. Office number 2"
        elif position == "process":
            return "We have 3 techs: Derek and Justion"
        elif position == "diesetter":
            return "We have 2 Die-Setters: Cly Sills and Atiba Williams"
        elif position == "mezz":
            return "Badr Aljahmi is the MEZZ"
        return "Choose a molding tech position"

    elif option == "coating":
        return "We have Zack and Amar as a coating maintenance team"

    elif option == "maintenance":
        return "Maintenance team works for molding and assembly: Deain, Brat, and Mick"

    return "No data found"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/operators", methods=["POST"])
def operators():
    data = request.get_json()
    team = data.get("team")
    group = data.get("group")
    result = get_operators(team, group)
    return jsonify(result)


@app.route("/superteam", methods=["POST"])
def superteam():
    data = request.get_json()
    choice = data.get("choice")
    result = get_super_team(choice)
    return jsonify({"result": result})


@app.route("/tech", methods=["POST"])
def tech():
    data = request.get_json()
    option = data.get("option")
    position = data.get("position")
    result = get_tech(option, position)
    return jsonify({"result": result})


@app.route("/hilo")
def hilo():
    return jsonify({"result": "2 Hi-Lo Drivers: Alonzo, Lucki"})


@app.route("/quality")
def quality():
    return jsonify({"result": "Quality lead is Marsia. Backup quality lead is Benissa"})


if __name__ == "__main__":
    app.run(debug=True)