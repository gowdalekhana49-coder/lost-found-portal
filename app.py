from flask import Flask, render_template, request

app = Flask(__name__, template_folder='.')

lost_items = []
found_items = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/view_lost')
def view_lost():
    return render_template('view_lost.html', lost_items=lost_items)

@app.route('/lost', methods=['GET', 'POST'])
def lost():
    message = ""

    if request.method == 'POST':
        item = request.form.get('item')
        description = request.form.get('description')
        contact = request.form.get('contact')
        date = request.form.get('date')

        lost_items.append({
            'item': item,
            'description': description,
            'contact': contact,
            'date': date
        })

        message = "Lost item submitted successfully!"

    return render_template('lost.html', message=message)

@app.route('/found', methods=['GET', 'POST'])
def found():
    message = ""

    if request.method == 'POST':
        item = request.form.get('item')
        description = request.form.get('description')
        contact = request.form.get('contact')
        date = request.form.get('date')

        found_items.append({
            'item': item,
            'description': description,
            'contact': contact,
            'date': date
        })

        message = "Found item submitted successfully!"

    return render_template('found.html', message=message)

@app.route('/search', methods=['GET', 'POST'])
def search():
    results = []
    keyword = ""

    if request.method == 'POST':
        keyword = request.form.get('keyword', '').lower()

        for item in lost_items:
            if keyword in item['item'].lower():
                results.append({
                    **item,
                    'type': 'Lost'
                })

        for item in found_items:
            if keyword in item['item'].lower():
                results.append({
                    **item,
                    'type': 'Found'
                })

    return render_template(
        'search.html',
        results=results,
        keyword=keyword
    )
    @app.route('/admin')
def admin():
    return render_template(
        'admin.html',
        lost_items=lost_items,
        found_items=found_items
    )

if __name__ == '__main__':
    @app.route('/admin')
def admin():
    return render_template(
        'admin.html',
        lost_items=lost_items,
        found_items=found_items
    )
    app.run(debug=True)