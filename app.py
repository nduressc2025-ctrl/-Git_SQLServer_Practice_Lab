import re

from flask import Flask, jsonify, render_template, request
from sqlalchemy import select

from database import SessionLocal
from models import User

app = Flask(__name__)
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
PHONE_RE = re.compile(r"^[0-9+\-()\s]{7,30}$")


def to_dict(u):
    return {"id": u.UserId, "name": u.Name, "email": u.Email,
            "phone": u.Phone, "fatherName": u.FatherName,
            "createdAt": u.CreatedAt.isoformat() + "Z"}


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/users")
def list_users():
    with SessionLocal() as db:
        rows = db.scalars(select(User).order_by(User.UserId.desc())).all()
        return jsonify([to_dict(u) for u in rows])


@app.post("/api/users")
def create_user():
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip()
    phone = (data.get("phone") or "").strip()
    father_name = (data.get("fatherName") or "").strip()
    errors = {}
    if not name or len(name) > 150:
        errors["name"] = "Name is required (max 150 characters)."
    if not EMAIL_RE.match(email) or len(email) > 255:
        errors["email"] = "Enter a valid email."
    if not PHONE_RE.match(phone):
        errors["phone"] = "Enter a valid phone number."
    if not father_name or len(father_name) > 150:
        errors["fatherName"] = "Father name is required (max 150 characters)."
    if errors:
        return jsonify({"errors": errors}), 400
    with SessionLocal() as db:
        u = User(Name=name, Email=email, Phone=phone, FatherName=father_name)
        db.add(u)
        db.commit()
        db.refresh(u)
        return jsonify(to_dict(u)), 201


@app.put("/api/users/<int:user_id>")
def update_user(user_id):
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip()
    phone = (data.get("phone") or "").strip()
    father_name = (data.get("fatherName") or "").strip()
    errors = {}
    if not name or len(name) > 150:
        errors["name"] = "Name is required (max 150 characters)."
    if not EMAIL_RE.match(email) or len(email) > 255:
        errors["email"] = "Enter a valid email."
    if not PHONE_RE.match(phone):
        errors["phone"] = "Enter a valid phone number."
    if not father_name or len(father_name) > 150:
        errors["fatherName"] = "Father name is required (max 150 characters)."
    if errors:
        return jsonify({"errors": errors}), 400
    with SessionLocal() as db:
        u = db.get(User, user_id)
        if not u:
            return jsonify({"error": "Not found"}), 404
        u.Name = name
        u.Email = email
        u.Phone = phone
        u.FatherName = father_name
        db.commit()
        db.refresh(u)
        return jsonify(to_dict(u)), 200


@app.delete("/api/users/<int:user_id>")
def delete_user(user_id):
    with SessionLocal() as db:
        u = db.get(User, user_id)
        if not u:
            return jsonify({"error": "Not found"}), 404
        db.delete(u)
        db.commit()
        return "", 204


if __name__ == "__main__":
    app.run(debug=True)
