from flask import Flask, render_template, request, jsonify, flash, redirect, url_for
import mysql.connector

app = Flask(__name__)
app.secret_key = 'maria_system_pro_2026'

# Update 'YourPassword' with your actual MySQL password
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Subhash@1504', 
    'database': 'real_estate_db'
}

def get_db():
    return mysql.connector.connect(**db_config)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/properties')
def api_properties():
    loc = request.args.get('location', '')
    p_type = request.args.get('type', '')
    sort_val = request.args.get('sort', 'id') # Capture the sort choice
    
    conn = get_db(); cursor = conn.cursor(dictionary=True)
    
    # Base Query
    query = """
        SELECT p.*, COUNT(i.id) as approach_count 
        FROM Properties p 
        LEFT JOIN Inquiries i ON p.id = i.property_id 
        WHERE p.location LIKE %s
    """
    params = [f"%{loc}%"]
    
    if p_type:
        query += " AND p.property_type = %s"
        params.append(p_type)
    
    query += " GROUP BY p.id"
    
    # ADD THIS: Sorting Logic
    if sort_val == "price_asc":
        query += " ORDER BY p.price ASC"
    elif sort_val == "price_desc":
        query += " ORDER BY p.price DESC"
    elif sort_val == "approaches":
        query += " ORDER BY approach_count DESC"
    else:
        query += " ORDER BY p.id DESC"

    cursor.execute(query, tuple(params))
    props = cursor.fetchall()
    cursor.close(); conn.close()
    return jsonify(props)

@app.route('/api/approaches/<int:pid>')
def api_approaches(pid):
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT customer_name, offer_price FROM Inquiries WHERE property_id = %s ORDER BY created_at DESC", (pid,))
    data = cursor.fetchall()
    cursor.close(); conn.close()
    return jsonify(data)

@app.route('/submit_bid/<int:pid>', methods=['POST'])
def submit_bid(pid):
    conn = get_db(); cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO Inquiries (property_id, customer_name, offer_price, message_text) 
        VALUES (%s, %s, %s, %s)
    """, (pid, request.form['customer'], request.form['amount'], request.form['note']))
    conn.commit(); cursor.close(); conn.close()
    flash('Official bid submitted to the secure ledger.')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)