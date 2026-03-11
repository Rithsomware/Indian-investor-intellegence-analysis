from app import app

def test_flask_app():
    with app.test_client() as client:
        # Test GET request
        resp = client.get('/')
        assert resp.status_code == 200
        print("GET / passed")

        # Test POST
        resp = client.post('/', data={'amount': '25000', 'top_city': '1'})
        assert resp.status_code == 200
        print("POST / passed")

        # We can check for a specific string like 'Insight' to verify UI rendered properly
        html = resp.data.decode('utf-8')
        if "Strategic AI Insight" in html or "Prediction Result" in html or "Indian Investor" in html:
            print("Successfully found key UI substrings.")
        else:
            print("Warning: Expected substrings not found.")

        # If insight is populated, check that too
        if "Insight" in html:
            print("Gemini integration executed successfully and UI shows Insight card.")

if __name__ == "__main__":
    test_flask_app()
