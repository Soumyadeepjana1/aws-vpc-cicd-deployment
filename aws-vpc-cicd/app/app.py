from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>AWS VPC CI/CD Project</h1>
    <h2>Application Deployed Successfully!</h2>
    <p>Technology: Python + Docker</p>
    <p>Deployment: Jenkins CI/CD</p>
    <p>Cloud: AWS</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
