import os
import json
import requests
from dotenv import load_dotenv
from flask import render_template, request, redirect

load_dotenv()

class ninjaone_caller:

    def __init__(self):
        self.client_id = os.getenv('client_id')
        self.client_secret = os.getenv('client_secret')
        self.redirect_url = os.getenv('redirect_url')
        self.auth_url = os.getenv('auth_url')
        self.token_url = os.getenv('token_url')
        self.ticket_endpoint = os.getenv('ticket_endpoint')

    def login(self):
            return redirect(self.auth_url)
    
    def callback(self):
            code = request.args.get("code")
            if not code:
                return "Authorization failed"
            
            token = self.get_token(code)

            with open("token.json", "w") as f:
                json.dump(token, f, indent=4)

            return render_template('confirmation.html', code=code, token=token)

    def get_token(self, code):
        data = {
                "grant_type": "authorization_code",
                "client_id": self.client_id,
                "client_secret": self.client_secret,
                "code": code,
                "redirect_uri": self.redirect_url
        }
            
        response = requests.post(self.token_url,data=data)
        token = response.json()

        return token
    
    def refresh_token(self):
        with open('token.json','r') as file:
            token_file = json.load(file)

        refresh_token = token_file["refresh_token"]

        data = {
                "grant_type": "refresh_token",
                "client_id": self.client_id,
                "client_secret": self.client_secret,
                "refresh_token": refresh_token
        }

        response = requests.post(self.token_url, data=data)

        new_token = response.json()

        with open('token.json', 'w') as file:
            json.dump(new_token, file, indent=4)

        return new_token  

    def create_ticket(self, Item):
        with open('token.json','r') as file:
            token_file = json.load(file)

        token = token_file["access_token"]

        endpoint = self.ticket_endpoint

        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        }

        payload = {
        "subject": Item,
        "priority": "NONE",
        "status": "OPEN",
        "ticketFormId": 1,
        "clientId": 1,  
        "assignedAppUserId": 1
        }
        r = requests.post(endpoint, json=payload, headers=headers)

        print(r.status_code)
        print(r.text)   

    def list_ticket_types(self):
        with open('token.json','r') as file:
            token_file = json.load(file)

        token = token_file["access_token"]
        endpoint = "https://your-domain.rmmservice.com/v2/ticketing/statuses"

        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json"
        }
        r = requests.get(endpoint,headers=headers)
        response = r.text
        data = json.loads(response)
        with open("listoftickets.json", 'w') as json_file:
            json.dump(data, json_file, indent=4)
        
