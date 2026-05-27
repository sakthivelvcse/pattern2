from flask import Flask, render_template, request
import time

app = Flask(__name__)

def function1(txt, pat, m, n):
    for i in range(m - n + 1):
        if txt[i:i+n] == pat:
            return i
    return -1

@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    txt_len = None
    pat_len = None
    execution_time = None

    if request.method == "POST":

        text_file = request.files["textfile"]
        pattern_file = request.files["patternfile"]

        txt = text_file.read().decode("utf-8").strip()
        pat = pattern_file.read().decode("utf-8").strip()

        stime = time.time()

        result = function1(txt, pat, len(txt), len(pat))

        etime = time.time()

        txt_len = len(txt)
        pat_len = len(pat)

        execution_time = (etime - stime)

    return render_template(
        "index.html",
        result=result,
        txt_len=txt_len,
        pat_len=pat_len,
        execution_time=execution_time
    )

if __name__ == "__main__":
    app.run(debug=True)