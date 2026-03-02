from flask import Flask, request
import threading

class ApproveServer:
    def __init__(self):
        self.flag = False
        self.username = None
        self.app = Flask(__name__)

        @self.app.route("/approve")
        def approve():
            self.username = request.args.get("username")
            self.flag = True
            print(f"✅ Flask route '/approve' CALLED! Approved user: {self.username}")
            return f"✅ User '{self.username}' approved successfully."

        @self.app.route("/test")
        def test():
            print("✅ Flask route '/test' CALLED!")
            return "✅ Flask server is running!"

    def run(self):
        print("Starting Flask server on http://localhost:5000 ...")
        thread = threading.Thread(
            target=self.app.run,
            kwargs={"port": 5000, "use_reloader": False}
        )
        thread.daemon = True
        thread.start()

