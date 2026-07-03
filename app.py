from flask import Flask, send_from_directory

app = Flask(__name__)


@app.route("/")
def hello():
    return """
    <!doctype html>
    <html lang="en">
    <head>
      <meta charset="utf-8">
      <meta name="viewport" content="width=device-width, initial-scale=1">
      <title>Python App Presentation</title>
      <style>
        * {
          box-sizing: border-box;
        }

        body {
          margin: 0;
          min-height: 100vh;
          font-family: Arial, Helvetica, sans-serif;
          color: #111827;
          background: #f8fafc;
          overflow: hidden;
        }

        canvas {
          position: fixed;
          inset: 0;
          width: 100%;
          height: 100%;
        }

        main {
          position: relative;
          z-index: 1;
          min-height: 100vh;
          display: grid;
          place-items: center;
          padding: 24px;
        }

        section {
          width: min(720px, 100%);
          padding: 40px;
          border: 1px solid rgba(148, 163, 184, 0.5);
          border-radius: 8px;
          background: rgba(255, 255, 255, 0.82);
          box-shadow: 0 24px 70px rgba(15, 23, 42, 0.14);
          backdrop-filter: blur(16px);
        }

        h1 {
          margin: 0 0 14px;
          font-size: clamp(2.4rem, 8vw, 5rem);
          line-height: 1;
          letter-spacing: 0;
        }

        p {
          margin: 0 0 22px;
          color: #475569;
          font-size: 1.08rem;
          line-height: 1.7;
        }

        .status {
          display: inline-flex;
          align-items: center;
          gap: 10px;
          min-height: 40px;
          padding: 0 14px;
          border: 1px solid #cbd5e1;
          border-radius: 8px;
          background: #ffffff;
          color: #0f766e;
          font-weight: 700;
        }

        .dot {
          width: 10px;
          height: 10px;
          border-radius: 50%;
          background: #14b8a6;
          box-shadow: 0 0 0 6px rgba(20, 184, 166, 0.16);
        }
      </style>
    </head>
    <body>
      <canvas id="presentation"></canvas>
      <main>
        <section>
          <h1>Hello, Python</h1>
          <p>This page is served by Flask. The animated background is handled by app.js in the browser.</p>
          <div class="status"><span class="dot"></span>Flask app running</div>
        </section>
      </main>
      <script src="/app.js"></script>
    </body>
    </html>
    """


@app.route("/app.js")
def javascript():
    return send_from_directory(".", "app.js")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
