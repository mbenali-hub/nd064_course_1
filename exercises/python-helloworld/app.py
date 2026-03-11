import sys

from flask import Flask
import json
import logging
app = Flask(__name__)

logging.basicConfig(
    #filename='app.log',
    stream=sys.stdout,
    level=logging.INFO
)

# Activar logger de werkzeug
logging.getLogger('werkzeug').setLevel(logging.INFO)

@app.route("/")
def hello():
    return "Hello World!"


@app.route("/status")
def status():
    response = app.response_class(
            response=json.dumps({"result":"OK - healthy"}),
            status=200,
            mimetype='application/json'
    )
    app.logger.info("Request to the endpoint {status}:succesfull")
    return response

@app.route("/metrics")
def metrics():
    response = app.response_class(
        response=json.dumps({"status":"success","code":0,"data":{"UserCount":140,"UserCountActive":23}}),
        status=200,
        mimetype='application/json'
    )
    app.logger.info("Request to the endpoint {metrics}:succesfull")
   
    return response
if __name__ == "__main__":
    app.run(host='0.0.0.0')
