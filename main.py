from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import random

app = FastAPI()

# create the first secret number
secret_number = random.randint(1, 10)

@app.get("/", response_class=HTMLResponse)
def game_page():
    return """
    <html>
        <head>
            <title>Guess Game</title>
        </head>
        <body style="font-family:Arial; text-align:center; margin-top:50px;">
            <h1>🎮 Guess the Number</h1>
            <p>I am thinking of a number between <b>1 and 10</b></p>

            <form action="/guess">
                <input type="number" name="number" required>
                <br><br>
                <button type="submit">Guess</button>
            </form>
        </body>
    </html>
    """

@app.get("/guess", response_class=HTMLResponse)
def guess(number: int):
    global secret_number   # ✅ global used correctly

    if number < secret_number:
        result = "Too small 😅"
    elif number > secret_number:
        result = "Too big 😬"
    else:
        result = "🎉 Correct! You won!"
        secret_number = random.randint(1, 10)  # ✅ new number after win

    return f"""
    <html>
        <body style="font-family:Arial; text-align:center; margin-top:50px;">
            <h1>{result}</h1>
            <a href="/">Play again</a>
        </body>
    </html>
    """

