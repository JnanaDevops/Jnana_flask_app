from flask import Flask, request, render_template_string

app = Flask(__name__)

html_form = '''
<form method="post">
  <label>Item: <input type="text" name="item" required></label><br>
  <label>Price: <input type="number" step="0.01" name="price" required></label><br>
  <label>Quantity: <input type="number" name="quantity" required></label><br><br>
  <input type="submit" value="Buy">
</form>
{% if total_price is not none %}
  <p>You have bought total {{ quantity }} - {{ item }}'s</p>
  <p>Total price is: Rs. {{ total_price }}</p>
{% endif %}
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    total_price = None
    item = quantity = None
    if request.method == 'POST':
        item = request.form['item']
        price = float(request.form['price'])
        quantity = int(request.form['quantity'])
        total_price = price * quantity
    return render_template_string(html_form, total_price=total_price, item=item, quantity=quantity)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

