# from flask import Flask, render_template, request, redirect
# import sqlite3

# app = Flask(__name__)

# # ================= LOGIN PAGE =================

# @app.route('/')
# def login():
#     return render_template('login.html')


# # ================= REGISTER PAGE =================

# @app.route('/register', methods=['GET', 'POST'])
# def register():

#     if request.method == 'POST':

#         username = request.form['username']
#         email = request.form['email']
#         password = request.form['password']

#         conn = sqlite3.connect('database.db')
#         cursor = conn.cursor()

#         cursor.execute(
#             "INSERT INTO users(username,email,password) VALUES(?,?,?)",
#             (username, email, password)
#         )

#         conn.commit()
#         conn.close()

#         return render_template(
#             'register.html',
#             success="Registration Successful! Please Login."
#         )

#     return render_template('register.html')


# # ================= LOGIN VALIDATION =================

# @app.route('/checklogin', methods=['POST'])
# def checklogin():

#     username = request.form['username']
#     password = request.form['password']

#     conn = sqlite3.connect('database.db')
#     cursor = conn.cursor()

#     cursor.execute(
#         "SELECT * FROM users WHERE username=? AND password=?",
#         (username, password)
#     )

#     user = cursor.fetchone()

#     conn.close()

#     if user:

#         return redirect('/home')

#     else:

#         return render_template(
#             'login.html',
#             error="Invalid Username or Password"
#         )


# # ================= HOME PAGE =================

# @app.route('/home')
# def home():

#     conn = sqlite3.connect('database.db')
#     cursor = conn.cursor()

#     cursor.execute("SELECT * FROM products")

#     products = cursor.fetchall()

#     conn.close()

#     return render_template(
#         'home.html',
#         products=products
#     )


# # ================= ADD TO CART =================

# @app.route('/addtocart/<name>/<int:price>')
# def addtocart(name, price):

#     conn = sqlite3.connect('database.db')
#     cursor = conn.cursor()

#     cursor.execute(
#         "INSERT INTO cart(product_name,price) VALUES(?,?)",
#         (name, price)
#     )

#     conn.commit()
#     conn.close()

#     return redirect('/cart')


# # ================= CART PAGE =================

# @app.route('/cart')
# def cart():

#     conn = sqlite3.connect('database.db')
#     cursor = conn.cursor()

#     cursor.execute("SELECT * FROM cart")

#     items = cursor.fetchall()

#     total = sum(item[2] for item in items)

#     conn.close()

#     return render_template(
#         'cart.html',
#         items=items,
#         total=total
#     )


# # ================= REMOVE FROM CART =================

# @app.route('/removefromcart/<int:id>')
# def removefromcart(id):

#     conn = sqlite3.connect('database.db')
#     cursor = conn.cursor()

#     cursor.execute(
#         "DELETE FROM cart WHERE id=?",
#         (id,)
#     )

#     conn.commit()
#     conn.close()

#     return redirect('/cart')


# # ================= PAYMENT PAGE =================

# @app.route('/payment')
# def payment():

#     conn = sqlite3.connect('database.db')
#     cursor = conn.cursor()

#     cursor.execute("SELECT * FROM cart")

#     items = cursor.fetchall()

#     conn.close()

#     # CHECK IF CART EMPTY

#     if len(items) == 0:

#         return """
#         <html>

#         <head>

#         <title>Empty Cart</title>

#         <style>

#         body{
#             font-family:Arial;
#             text-align:center;
#             margin-top:100px;
#             background:#f4f4f4;
#         }

#         a{
#             text-decoration:none;
#             background:#007bff;
#             color:white;
#             padding:12px 20px;
#             border-radius:5px;
#         }

#         </style>

#         </head>

#         <body>

#         <h1>Your Cart Is Empty</h1>

#         <br>

#         <a href='/home'>
#             Go Back To Shopping
#         </a>

#         </body>

#         </html>
#         """

#     return render_template('payment.html')


# # ================= PLACE ORDER =================

# @app.route('/placeorder', methods=['POST'])
# def placeorder():

#     conn = sqlite3.connect('database.db')
#     cursor = conn.cursor()

#     # CLEAR CART AFTER ORDER

#     cursor.execute("DELETE FROM cart")

#     conn.commit()
#     conn.close()

#     return """
#     <html>

#     <head>

#     <title>Order Success</title>

#     <style>

#     body{
#         font-family:Arial;
#         background:#f4f4f4;
#     }

#     .success-box{
#         width:400px;
#         background:white;
#         margin:100px auto;
#         padding:30px;
#         text-align:center;
#         border-radius:10px;
#         box-shadow:0 0 10px rgba(0,0,0,0.2);
#     }

#     h1{
#         color:green;
#     }

#     a{
#         text-decoration:none;
#         background:#007bff;
#         color:white;
#         padding:12px 20px;
#         border-radius:5px;
#     }

#     </style>

#     </head>

#     <body>

#     <div class='success-box'>

#         <h1>Order Placed Successfully!</h1>

#         <br><br>

#         <a href='/home'>
#             Continue Shopping
#         </a>

#     </div>

#     </body>

#     </html>
#     """


# # ================= LOGOUT =================

# @app.route('/logout')
# def logout():
#     return redirect('/')


# # ================= RUN APP =================

# if __name__ == '__main__':
#     app.run(debug=True)



from flask import Flask, render_template, request, redirect
import sqlite3
import random
import string

app = Flask(__name__)

# ================= DYNAMIC LOCATOR GENERATOR =================

def random_locator(prefix="id"):

    return prefix + "_" + ''.join(
        random.choices(
            string.ascii_letters + string.digits,
            k=8
        )
    )


# ================= LOGIN PAGE =================

@app.route('/')
def login():

    locators = {

        "username": random_locator("user"),
        "password": random_locator("pass"),
        "login_btn": random_locator("btn"),
        "form": random_locator("form")

    }

    return render_template(
        'login.html',
        locators=locators
    )


# ================= REGISTER PAGE =================

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users(username,email,password) VALUES(?,?,?)",
            (username, email, password)
        )

        conn.commit()
        conn.close()

        return render_template(
            'register.html',
            success="Registration Successful! Please Login."
        )

    return render_template('register.html')


# ================= LOGIN VALIDATION =================

@app.route('/checklogin', methods=['POST'])
def checklogin():

    username = request.form['username']
    password = request.form['password']

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )

    user = cursor.fetchone()

    conn.close()

    if user:

        return redirect('/home')

    else:

        locators = {

            "username": random_locator("user"),
            "password": random_locator("pass"),
            "login_btn": random_locator("btn"),
            "form": random_locator("form")

        }

        return render_template(
            'login.html',
            error="Invalid Username or Password",
            locators=locators
        )


# ================= HOME PAGE =================

@app.route('/home')
def home():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products")

    products = cursor.fetchall()

    conn.close()

    # DYNAMIC LOCATORS

    locators = {

        "products_section": random_locator("products"),
        "card": random_locator("card"),
        "add_btn": random_locator("add"),
        "navbar": random_locator("nav"),
        "title": random_locator("title")

    }

    return render_template(
        'home.html',
        products=products,
        locators=locators
    )


# ================= ADD TO CART =================

@app.route('/addtocart/<name>/<int:price>')
def addtocart(name, price):

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO cart(product_name,price) VALUES(?,?)",
        (name, price)
    )

    conn.commit()
    conn.close()

    return redirect('/cart')


# ================= CART PAGE =================

@app.route('/cart')
def cart():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM cart")

    items = cursor.fetchall()

    total = sum(item[2] for item in items)

    conn.close()

    return render_template(
        'cart.html',
        items=items,
        total=total
    )


# ================= REMOVE FROM CART =================

@app.route('/removefromcart/<int:id>')
def removefromcart(id):

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM cart WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/cart')


# ================= PAYMENT PAGE =================

@app.route('/payment')
def payment():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM cart")

    items = cursor.fetchall()

    conn.close()

    # CHECK IF CART EMPTY

    if len(items) == 0:

        return """
        <html>

        <head>

        <title>Empty Cart</title>

        <style>

        body{
            font-family:Arial;
            text-align:center;
            margin-top:100px;
            background:#f4f4f4;
        }

        a{
            text-decoration:none;
            background:#007bff;
            color:white;
            padding:12px 20px;
            border-radius:5px;
        }

        </style>

        </head>

        <body>

        <h1>Your Cart Is Empty</h1>

        <br>

        <a href='/home'>
            Go Back To Shopping
        </a>

        </body>

        </html>
        """

    return render_template('payment.html')


# ================= PLACE ORDER =================

@app.route('/placeorder', methods=['POST'])
def placeorder():

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    # CLEAR CART AFTER ORDER

    cursor.execute("DELETE FROM cart")

    conn.commit()
    conn.close()

    return """
    <html>

    <head>

    <title>Order Success</title>

    <style>

    body{
        font-family:Arial;
        background:#f4f4f4;
    }

    .success-box{
        width:400px;
        background:white;
        margin:100px auto;
        padding:30px;
        text-align:center;
        border-radius:10px;
        box-shadow:0 0 10px rgba(0,0,0,0.2);
    }

    h1{
        color:green;
    }

    a{
        text-decoration:none;
        background:#007bff;
        color:white;
        padding:12px 20px;
        border-radius:5px;
    }

    </style>

    </head>

    <body>

    <div class='success-box'>

        <h1>Order Placed Successfully!</h1>

        <br><br>

        <a href='/home'>
            Continue Shopping
        </a>

    </div>

    </body>

    </html>
    """


# ================= LOGOUT =================

@app.route('/logout')
def logout():
    return redirect('/')


# ================= RUN APP =================

if __name__ == '__main__':
    app.run(debug=True)