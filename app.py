from flask import (
    Flask,
    render_template,
    request,
    jsonify
)

from database import (
    initialize_database,
    create_resume,
    get_all_resumes,
    get_resume,
    update_resume,
    delete_resume
)


app = Flask(__name__)


# ----------------------------------------
# DATABASE INITIALIZATION
# ----------------------------------------

initialize_database()


# ----------------------------------------
# FRONTEND
# ----------------------------------------

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify({
        "status": "Backend running",
        "database": "Connected"
    })


# ----------------------------------------
# GET ALL RESUMES
# ----------------------------------------

@app.route("/api/resumes", methods=["GET"])
def resumes():

    return jsonify({
        "success": True,
        "resumes": get_all_resumes()
    })


# ----------------------------------------
# GET ONE RESUME
# ----------------------------------------

@app.route("/api/resumes/<int:resume_id>", methods=["GET"])
def resume(resume_id):

    data = get_resume(resume_id)

    if not data:

        return jsonify({
            "success": False,
            "message": "Resume not found"
        }), 404

    return jsonify({
        "success": True,
        "resume": data
    })


# ----------------------------------------
# CREATE RESUME
# ----------------------------------------

@app.route("/api/resumes", methods=["POST"])
def create():

    body = request.get_json()

    if not body:

        return jsonify({
            "success": False,
            "message": "No data received"
        }), 400


    title = body.get(
        "title",
        "My Resume"
    )

    data = body.get(
        "data",
        {}
    )


    resume_id = create_resume(
        title,
        data
    )


    return jsonify({
        "success": True,
        "message": "Resume created",
        "id": resume_id
    }), 201


# ----------------------------------------
# UPDATE RESUME
# ----------------------------------------

@app.route(
    "/api/resumes/<int:resume_id>",
    methods=["PUT"]
)
def update(resume_id):

    body = request.get_json()

    if not body:

        return jsonify({
            "success": False,
            "message": "No data received"
        }), 400


    title = body.get(
        "title",
        "My Resume"
    )

    data = body.get(
        "data",
        {}
    )


    updated = update_resume(
        resume_id,
        title,
        data
    )


    if not updated:

        return jsonify({
            "success": False,
            "message": "Resume not found"
        }), 404


    return jsonify({
        "success": True,
        "message": "Resume updated"
    })


# ----------------------------------------
# DELETE RESUME
# ----------------------------------------

@app.route(
    "/api/resumes/<int:resume_id>",
    methods=["DELETE"]
)
def delete(resume_id):

    deleted = delete_resume(
        resume_id
    )


    if not deleted:

        return jsonify({
            "success": False,
            "message": "Resume not found"
        }), 404


    return jsonify({
        "success": True,
        "message": "Resume deleted"
    })


# ----------------------------------------
# RUN SERVER
# ----------------------------------------

if __name__ == "__main__":

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )