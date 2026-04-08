from flask import Flask, render_template, request, jsonify, session

app = Flask(__name__)
app.secret_key = "비밀키아무거나입력"

users = {}

# 페이지 라우팅
@app.route("/")
def login():
    return render_template("login.html")

@app.route("/register")
def register():
    return render_template("register.html")

@app.route("/tap")
def tap():
    return render_template("tap.html")

# 로그인 API
@app.route("/api/login", methods=["POST"])
def api_login():
    data = request.get_json()
    user_id = data.get("user_id")
    user_pw = data.get("user_pw")

    if user_id not in users:
        return jsonify({"success": False, "message": "존재하지 않는 아이디입니다."})
    elif users[user_id] != user_pw:
        return jsonify({"success": False, "message": "비밀번호가 틀렸습니다."})
    else:
        session["user"] = user_id
        return jsonify({"success": True, "message": "로그인 성공"})

# 회원가입 API
@app.route("/api/register", methods=["POST"])
def api_register():
    data = request.get_json()
    user_id = data.get("user_id")
    user_pw = data.get("user_pw")
    user_pw_check = data.get("user_pw_check")

    if not user_id or not user_pw:
        return jsonify({"success": False, "message": "아이디와 비밀번호를 입력해주세요."})
    elif user_id in users:
        return jsonify({"success": False, "message": "이미 존재하는 아이디입니다."})
    elif user_pw != user_pw_check:
        return jsonify({"success": False, "message": "비밀번호가 일치하지 않습니다."})
    else:
        users[user_id] = user_pw
        return jsonify({"success": True, "message": "회원가입 성공"})

# 로그아웃 API
@app.route("/api/logout", methods=["POST"])
def api_logout():
    session.pop("user", None)
    return jsonify({"success": True})

if __name__ == "__main__":
    app.run(debug=True)