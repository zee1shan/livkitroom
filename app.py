from flask import Flask,jsonify,request,render_template
from dotenv import load_dotenv
from livekit.api import AccessToken,VideoGrants
import os

load_dotenv()

app=Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/token")
def token():
    token=(AccessToken(
        os.getenv("LIVEKIT_API_KEY"),
        os.getenv("LIVEKIT_API_SECRET")
        )
        .with_identity("Zeeshan")
        .with_grants(
            VideoGrants(
                room_join=True,
                room="demo-room"
        )
    )).to_jwt()
    # jwt=token.to_jwt()
    return jsonify({
        "token":token,
        "url":os.getenv("LIVEKIT_URL")
    })

if(__name__=='__main__'):
    app.run(debug=True)