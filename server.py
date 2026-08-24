import json
import os
import socketserver
from http.server import HTTPServer, BaseHTTPRequestHandler

# Dataset defined directly inside the script
DATA = {
    "cardholder_details": {
        "full_name": "Popy Santos",
        "street_address": "Little Havana",
        "city": "New York",
        "state": "New York",
        "postal_code": "846290",
        "country": "USA"
    },
    "cards": [
        {"card_type": "JCB", "issuer": "/", "country": "UNITED STATES 🇺🇸", "card_number": "3568900643776932", "expiration_month": "10", "expiration_year": "2032", "cvv": "662"},
        {"card_type": "JCB", "issuer": "/", "country": "UNITED STATES 🇺🇸", "card_number": "3568900410438179", "expiration_month": "11", "expiration_year": "2029", "cvv": "744"},
        {"card_type": "JCB", "issuer": "/", "country": "UNITED STATES 🇺🇸", "card_number": "3568900230474594", "expiration_month": "03", "expiration_year": "2030", "cvv": "560"},
        {"card_type": "JCB", "issuer": "/", "country": "UNITED STATES 🇺🇸", "card_number": "3568908746418765", "expiration_month": "11", "expiration_year": "2027", "cvv": "536"},
        {"card_type": "JCB", "issuer": "/", "country": "UNITED STATES 🇺🇸", "card_number": "3568908089520821", "expiration_month": "07", "expiration_year": "2032", "cvv": "816"},
        {"card_type": "JCB", "issuer": "/", "country": "UNITED STATES 🇺🇸", "card_number": "3568901691547662", "expiration_month": "07", "expiration_year": "2026", "cvv": "495"},
        {"card_type": "JCB", "issuer": "/", "country": "UNITED STATES 🇺🇸", "card_number": "3568901301048960", "expiration_month": "07", "expiration_year": "2030", "cvv": "868"},
        {"card_type": "JCB", "issuer": "/", "country": "UNITED STATES 🇺🇸", "card_number": "3568900096346530", "expiration_month": "07", "expiration_year": "2025", "cvv": "100"},
        {"card_type": "JCB", "issuer": "/", "country": "UNITED STATES 🇺🇸", "card_number": "3568905605702222", "expiration_month": "07", "expiration_year": "2031", "cvv": "674"},
        {"card_type": "JCB", "issuer": "/", "country": "UNITED STATES 🇺🇸", "card_number": "3568900081349713", "expiration_month": "04", "expiration_year": "2028", "cvv": "840"},
        {"card_type": "VISA - DEBIT - CLASSIC", "issuer": "NAVY F.C.U.", "country": "UNITED STATES 🇺🇸", "card_number": "4000222740987179", "expiration_month": "06", "expiration_year": "2030", "cvv": "797"},
        {"card_type": "VISA - DEBIT - CLASSIC", "issuer": "NAVY F.C.U.", "country": "UNITED STATES 🇺🇸", "card_number": "4000222119346668", "expiration_month": "06", "expiration_year": "2031", "cvv": "984"},
        {"card_type": "VISA - DEBIT - CLASSIC", "issuer": "NAVY F.C.U.", "country": "UNITED STATES 🇺🇸", "card_number": "4000220682945593", "expiration_month": "11", "expiration_year": "2029", "cvv": "514"},
        {"card_type": "VISA - DEBIT - CLASSIC", "issuer": "NAVY F.C.U.", "country": "UNITED STATES 🇺🇸", "card_number": "4000222484443355", "expiration_month": "11", "expiration_year": "2032", "cvv": "915"},
        {"card_type": "VISA - DEBIT - CLASSIC", "issuer": "NAVY F.C.U.", "country": "UNITED STATES 🇺🇸", "card_number": "4000223262183403", "expiration_month": "08", "expiration_year": "2030", "cvv": "884"},
        {"card_type": "VISA - DEBIT - CLASSIC", "issuer": "NAVY F.C.U.", "country": "UNITED STATES 🇺🇸", "card_number": "4000222124430887", "expiration_month": "02", "expiration_year": "2032", "cvv": "541"},
        {"card_type": "VISA - DEBIT - CLASSIC", "issuer": "NAVY F.C.U.", "country": "UNITED STATES 🇺🇸", "card_number": "4000228426147244", "expiration_month": "12", "expiration_year": "2032", "cvv": "247"},
        {"card_type": "VISA - DEBIT - CLASSIC", "issuer": "NAVY F.C.U.", "country": "UNITED STATES 🇺🇸", "card_number": "4000227265438953", "expiration_month": "01", "expiration_year": "2032", "cvv": "549"},
        {"card_type": "VISA - DEBIT - CLASSIC", "issuer": "NAVY F.C.U.", "country": "UNITED STATES 🇺🇸", "card_number": "4000220569034982", "expiration_month": "06", "expiration_year": "2029", "cvv": "262"},
        {"card_type": "VISA - DEBIT - CLASSIC", "issuer": "NAVY F.C.U.", "country": "UNITED STATES 🇺🇸", "card_number": "4000221977108939", "expiration_month": "05", "expiration_year": "2030", "cvv": "322"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239933587515127", "expiration_month": "12", "expiration_year": "2029", "cvv": "726"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239935460180408", "expiration_month": "05", "expiration_year": "2027", "cvv": "237"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239938106043428", "expiration_month": "06", "expiration_year": "2027", "cvv": "473"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239938457536376", "expiration_month": "01", "expiration_year": "2030", "cvv": "422"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239938112780161", "expiration_month": "02", "expiration_year": "2027", "cvv": "672"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239934611733876", "expiration_month": "05", "expiration_year": "2030", "cvv": "788"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239932515855480", "expiration_month": "07", "expiration_year": "2027", "cvv": "992"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239937510130813", "expiration_month": "02", "expiration_year": "2029", "cvv": "649"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239937880802215", "expiration_month": "08", "expiration_year": "2026", "cvv": "888"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239933613236250", "expiration_month": "08", "expiration_year": "2026", "cvv": "221"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239938617757086", "expiration_month": "01", "expiration_year": "2027", "cvv": "550"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239935752330240", "expiration_month": "05", "expiration_year": "2027", "cvv": "655"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239934643548326", "expiration_month": "11", "expiration_year": "2026", "cvv": "787"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239938534678704", "expiration_month": "06", "expiration_year": "2028", "cvv": "596"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239933536558806", "expiration_month": "08", "expiration_year": "2027", "cvv": "662"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239930266180371", "expiration_month": "11", "expiration_year": "2029", "cvv": "912"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239936106721316", "expiration_month": "06", "expiration_year": "2027", "cvv": "911"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239935424178464", "expiration_month": "11", "expiration_year": "2029", "cvv": "206"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239936723325277", "expiration_month": "04", "expiration_year": "2029", "cvv": "211"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239935544486805", "expiration_month": "11", "expiration_year": "2028", "cvv": "934"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239938417401810", "expiration_month": "03", "expiration_year": "2027", "cvv": "617"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239931723252308", "expiration_month": "03", "expiration_year": "2027", "cvv": "327"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239937088134056", "expiration_month": "05", "expiration_year": "2029", "cvv": "918"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239933445381464", "expiration_month": "05", "expiration_year": "2029", "cvv": "378"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239934562612111", "expiration_month": "10", "expiration_year": "2029", "cvv": "260"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239930811421734", "expiration_month": "05", "expiration_year": "2029", "cvv": "930"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239938467744267", "expiration_month": "08", "expiration_year": "2027", "cvv": "599"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239932070185224", "expiration_month": "09", "expiration_year": "2027", "cvv": "685"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239931370356857", "expiration_month": "06", "expiration_year": "2027", "cvv": "869"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239930033547621", "expiration_month": "06", "expiration_year": "2026", "cvv": "779"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239932787754544", "expiration_month": "03", "expiration_year": "2030", "cvv": "513"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239930300037546", "expiration_month": "05", "expiration_year": "2026", "cvv": "872"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239937003802647", "expiration_month": "05", "expiration_year": "2030", "cvv": "324"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239935343833165", "expiration_month": "07", "expiration_year": "2029", "cvv": "358"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239931533886246", "expiration_month": "01", "expiration_year": "2027", "cvv": "877"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239935166223437", "expiration_month": "12", "expiration_year": "2029", "cvv": "128"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239935155535338", "expiration_month": "10", "expiration_year": "2029", "cvv": "957"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239937871361486", "expiration_month": "04", "expiration_year": "2026", "cvv": "227"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239937078635856", "expiration_month": "10", "expiration_year": "2026", "cvv": "912"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239932766184762", "expiration_month": "10", "expiration_year": "2030", "cvv": "857"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239931820848651", "expiration_month": "02", "expiration_year": "2026", "cvv": "172"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239931732083330", "expiration_month": "08", "expiration_year": "2029", "cvv": "777"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239936626707761", "expiration_month": "11", "expiration_year": "2027", "cvv": "638"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239933705012643", "expiration_month": "12", "expiration_year": "2028", "cvv": "504"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239937648373061", "expiration_month": "06", "expiration_year": "2028", "cvv": "985"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239935505017185", "expiration_month": "04", "expiration_year": "2028", "cvv": "801"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239933573643644", "expiration_month": "05", "expiration_year": "2027", "cvv": "126"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239936220237124", "expiration_month": "09", "expiration_year": "2027", "cvv": "691"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239936815471187", "expiration_month": "12", "expiration_year": "2027", "cvv": "840"},
        {"card_type": "MASTERCARD", "issuer": "CREDIT UNION", "country": "UNITED STATES 🇺🇸", "card_number": "5239932560726602", "expiration_month": "07", "expiration_year": "2030", "cvv": "298"}
    ]
}

class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/api/list-cc':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(DATA, indent=4).encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b'404 Not Found')

class ThreadingHTTPServer(socketserver.ThreadingMixIn, HTTPServer):
    daemon_threads = True

def run():
    port = int(os.getenv("PORT", 5900))
    server_address = ('', port)
    httpd = ThreadingHTTPServer(server_address, SimpleHTTPRequestHandler)
    print(f"Starting HTTP server on port {port}...")
    print(f"Endpoint available at: http://localhost:{port}/api/list-cc")
    httpd.serve_forever()

if __name__ == '__main__':
    run()
